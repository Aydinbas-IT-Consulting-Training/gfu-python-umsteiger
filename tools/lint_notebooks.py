"""Formatiert und prüft den Code der Lösungs-Notebooks mit ruff.

Zellen mit dem Tag ``raises-exception`` zeigen absichtlich fehlerhaften Code
und bleiben unberührt. Alle anderen Code-Zellen in ``notebooks/solutions/`` werden
mit ``ruff format`` formatiert und mit ``ruff check`` geprüft (Regeln in
``pyproject.toml``).

Aufruf: ``uv run python tools/lint_notebooks.py``

Mit ``--check`` wird nichts geschrieben: das Skript meldet unformatierte Zellen
und Lint-Fehler und endet dann mit Code 1.
"""

import argparse
import subprocess
import sys
import tempfile
from pathlib import Path

import nbformat

ROOT = Path(__file__).resolve().parent.parent
SOLUTIONS_DIR = ROOT / "notebooks" / "solutions"
CONFIG = ROOT / "pyproject.toml"
SKIP_TAG = "raises-exception"


def lintable(cell: nbformat.NotebookNode) -> bool:
    return cell.cell_type == "code" and SKIP_TAG not in cell.metadata.get("tags", [])


def ruff(*arguments: str) -> subprocess.CompletedProcess:
    command = [sys.executable, "-m", "ruff", *arguments, "--config", str(CONFIG)]
    return subprocess.run(command, capture_output=True, text=True, check=False)


def lint(source: Path, check_only: bool) -> bool:
    """Format and lint one notebook; return True if it is clean."""
    notebook = nbformat.read(source, as_version=4)
    # ruff sees a copy in which the intentionally broken cells are empty
    copy = nbformat.from_dict(notebook)
    for cell in copy.cells:
        if cell.cell_type == "code" and not lintable(cell):
            cell.source = ""
    clean = True
    with tempfile.TemporaryDirectory() as tmp:
        target = Path(tmp) / source.name
        nbformat.write(copy, target)
        if check_only:
            result = ruff("format", "--check", "--quiet", str(target))
            if result.returncode != 0:
                print(f"{source.name}: nicht formatiert")
                clean = False
        else:
            ruff("format", "--quiet", str(target))
            formatted = nbformat.read(target, as_version=4)
            changed = False
            for original, new in zip(notebook.cells, formatted.cells, strict=True):
                if lintable(original) and original.source != new.source:
                    original.source = new.source
                    changed = True
            if changed:
                nbformat.write(notebook, source)
                print(f"{source.name}: formatiert")
        result = ruff("check", "--quiet", str(target))
        if result.returncode != 0:
            shown = source.relative_to(ROOT).as_posix()
            print(result.stdout.replace(str(target), shown))
            clean = False
    return clean


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--check", action="store_true", help="nur prüfen, nichts schreiben"
    )
    args = parser.parse_args()
    results = [lint(path, args.check) for path in sorted(SOLUTIONS_DIR.glob("*.ipynb"))]
    if not all(results):
        sys.exit(1)
    print("ruff: alle Lösungs-Notebooks sauber")


if __name__ == "__main__":
    main()
