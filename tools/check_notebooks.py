"""Führt alle Lösungs-Notebooks aus und meldet unerwartete Fehler.

Zellen, die absichtlich einen Fehler zeigen, tragen den Tag ``raises-exception``.
``input()`` wird durch feste Antworten ersetzt, damit nichts blockiert.

Mit ``--save`` speichert das Skript die Ausgaben in ``loesungen/``, damit die
Lösungen auch auf GitHub mit Ergebnissen lesbar sind. Pfade dieses Rechners
in den Ausgaben werden dabei durch ``<Kursordner>`` bzw. ``~`` ersetzt.

Aufruf: ``uv run python tools/check_notebooks.py [--save]``
"""

import argparse
import sys
from pathlib import Path

import nbformat
from nbclient import NotebookClient
from nbclient.exceptions import CellExecutionError

ROOT = Path(__file__).resolve().parent.parent
SOLUTIONS_DIR = ROOT / "loesungen"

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
"""


def hide_local_paths(text: str) -> str:
    """Ersetzt Pfade dieses Rechners, damit keine Benutzernamen ins Repo gelangen."""
    return text.replace(str(ROOT), "<Kursordner>").replace(str(Path.home()), "~")


def save(path: Path, notebook: nbformat.NotebookNode) -> None:
    """Speichert die Ausgaben ohne die eingeschobene input()-Zelle."""
    notebook.cells.pop(0)
    for cell in notebook.cells:
        cell.metadata.pop("execution", None)
        for output in cell.get("outputs", []):
            if "text" in output:
                output.text = hide_local_paths(output.text)
            if "traceback" in output:
                output.traceback = [hide_local_paths(line) for line in output.traceback]
            for key, value in output.get("data", {}).items():
                if key.startswith("text/") and isinstance(value, str):
                    output.data[key] = hide_local_paths(value)
    nbformat.write(notebook, path)
    print(f"       gespeichert, {path.stat().st_size // 1024} KB")


def check(path: Path, store: bool) -> bool:
    notebook = nbformat.read(path, as_version=4)
    notebook.cells.insert(0, nbformat.v4.new_code_cell(FAKE_INPUT))
    client = NotebookClient(
        notebook, timeout=60, resources={"metadata": {"path": path.parent}}
    )
    try:
        client.execute()
    except CellExecutionError as error:
        print(f"FEHLER {path.name}\n{error}")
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
        help="Ausgaben in loesungen/ speichern, lokale Pfade ersetzt",
    )
    args = parser.parse_args()
    paths = sorted(SOLUTIONS_DIR.glob("*.ipynb"))
    results = [check(path, args.save) for path in paths]
    sys.exit(0 if all(results) else 1)


if __name__ == "__main__":
    main()
