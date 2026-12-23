"""Führt alle Lösungs-Notebooks aus und meldet unerwartete Fehler.

Zellen, die absichtlich einen Fehler zeigen, tragen den Tag ``raises-exception``.
``input()`` wird durch feste Antworten ersetzt, damit nichts blockiert.
Ein ``!``-Befehl mit Fehlercode gilt als Fehler, außer seine Zelle steht in
``EXPECTED_SHELL_FAILURES``.

Mit ``--save`` speichert das Skript die Ausgaben in ``notebooks/solutions/``, damit
die Lösungen auch auf GitHub mit Ergebnissen lesbar sind. Pfade dieses Rechners
in den Ausgaben werden dabei durch ``<Kursordner>`` bzw. ``~`` ersetzt.
Unterscheidet sich die Ausgabe einer Zelle nur in Uhrzeit, Laufzeit oder
Speicheradresse von der gespeicherten, bleibt die gespeicherte stehen.

Aufruf: ``uv run python tools/check_notebooks.py [--save]``
"""

import argparse
import json
import re
import sys
from pathlib import Path

import nbformat
from nbclient import NotebookClient
from nbclient.exceptions import CellExecutionError

ROOT = Path(__file__).resolve().parent.parent
SOLUTIONS_DIR = ROOT / "notebooks" / "solutions"

FAKE_INPUT = """\
import builtins
import itertools

_fields = itertools.cycle("123456789")
_tips = itertools.cycle(range(1, 101))


def _fake_input(prompt=""):
    print(prompt, end="")
    if "Feld" in prompt:
        return next(_fields)
    if "Tipp" in prompt:
        return str(next(_tips))
    if "Operator" in prompt:
        return "+"
    if "heißt" in prompt or "Name" in prompt:
        return "Ada"
    return "42"


builtins.input = _fake_input
get_ipython().kernel.raw_input = _fake_input

_ip = get_ipython()
_original_system = _ip.system


def _marking_system(command):
    _original_system(command)
    code = _ip.user_ns.get("_exit_code", 0)
    if code:
        print(f"@@shell-exit Code {code}: !{command}")


_ip.system = _marking_system
"""
MARKER = "@@shell-exit "

# Zellen, deren !-Befehle absichtlich mit Fehlercode enden (Befunde von ruff und
# ty, fehlschlagende Tests, Traceback-Demo). Jeder andere !-Befehl mit Fehlercode
# lässt die Prüfung scheitern.
EXPECTED_SHELL_FAILURES = {
    "06_fehler": {"c06-traceback-run"},
    "07_werkzeuge": {
        "c07-format-diff",
        "ea9ce7db",
        "c07-check-run",
        "c07-naming-check",
        "c07-prices-run",
        "e95c09de",
    },
    "11_standardbibliothek": {"c11-argparse-run", "97815111"},
}
HELPER = "check_helper"


def helper_cell(source: str) -> nbformat.NotebookNode:
    cell = nbformat.v4.new_code_cell(source)
    cell.metadata[HELPER] = True
    return cell


def unexpected_shell_failures(path: Path, notebook: nbformat.NotebookNode) -> list[str]:
    """Sucht die Marken der !-Befehle mit Fehlercode in den Ausgaben."""
    allowed = EXPECTED_SHELL_FAILURES.get(path.stem, set())
    return [
        f"Zelle {cell.get('id')}: {line.removeprefix(MARKER)}"
        for cell in notebook.cells
        if cell.get("id") not in allowed
        for output in cell.get("outputs", [])
        for line in output.get("text", "").splitlines()
        if line.startswith(MARKER)
    ]


def clean_text(text: str) -> str:
    """Entfernt die Marken und ersetzt Pfade dieses Rechners (Benutzernamen)."""
    lines = text.splitlines(keepends=True)
    text = "".join(line for line in lines if not line.startswith(MARKER))
    # IPython writes the home folder as "~" in tracebacks: hide that form too.
    root_from_home = str(ROOT).replace(str(Path.home()), "~", 1)
    for root in (str(ROOT), root_from_home):
        text = text.replace(root, "<Kursordner>")
    return text.replace(str(Path.home()), "~")


def merge_streams(outputs: list) -> list:
    """Lässt leere Textausgaben weg und fügt aufeinanderfolgende zusammen."""
    merged = []
    for output in outputs:
        if output.output_type == "stream":
            if not output.text:
                continue
            last = merged[-1] if merged else None
            if last and last.output_type == "stream" and last.name == output.name:
                last.text += output.text
                continue
        merged.append(output)
    return merged


# Teile einer Ausgabe, die bei jedem Lauf anders sind: Zeitstempel von loguru,
# Laufzeit von pytest, Speicheradressen.
RUN_NOISE = re.compile(
    r"\d{4}-\d\d-\d\d \d\d:\d\d:\d\d\.\d{3} [+-]\d\d:\d\d|in \d+\.\d\ds|0x[0-9a-f]+"
)


def without_noise(outputs: list) -> str:
    return RUN_NOISE.sub("*", json.dumps(outputs, sort_keys=True))


def save(path: Path, notebook: nbformat.NotebookNode) -> None:
    """Speichert die Ausgaben ohne die eingeschobenen Hilfszellen."""
    notebook.cells = [cell for cell in notebook.cells if not cell.metadata.get(HELPER)]
    stored = {
        cell.id: cell.get("outputs", [])
        for cell in nbformat.read(path, as_version=4).cells
    }
    for cell in notebook.cells:
        cell.metadata.pop("execution", None)
        for output in cell.get("outputs", []):
            if "text" in output:
                output.text = clean_text(output.text)
            if "traceback" in output:
                output.traceback = [clean_text(line) for line in output.traceback]
            for key, value in output.get("data", {}).items():
                if key.startswith("text/") and isinstance(value, str):
                    output.data[key] = clean_text(value)
        if "outputs" in cell:
            cell.outputs = merge_streams(cell.outputs)
            if without_noise(cell.outputs) == without_noise(stored[cell.id]):
                cell.outputs = stored[cell.id]
    nbformat.write(notebook, path)
    print(f"       gespeichert, {path.stat().st_size // 1024} KB")


def check(path: Path, store: bool) -> bool:
    notebook = nbformat.read(path, as_version=4)
    notebook.cells.insert(0, helper_cell(FAKE_INPUT))
    client = NotebookClient(
        notebook, timeout=60, resources={"metadata": {"path": path.parent}}
    )
    try:
        client.execute()
    except CellExecutionError as error:
        print(f"FEHLER {path.name}\n{error}")
        return False
    if problems := unexpected_shell_failures(path, notebook):
        print(f"FEHLER {path.name}")
        for problem in problems:
            print(f"       {problem}")
        return False
    print(f"ok     {path.name}")
    if store:
        save(path, notebook)
    return True


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--save",
        action="store_true",
        help="Ausgaben in notebooks/solutions/ speichern, lokale Pfade ersetzt",
    )
    args = parser.parse_args()
    paths = sorted(SOLUTIONS_DIR.glob("*.ipynb"))
    results = [check(path, args.save) for path in paths]
    sys.exit(0 if all(results) else 1)


if __name__ == "__main__":
    main()
