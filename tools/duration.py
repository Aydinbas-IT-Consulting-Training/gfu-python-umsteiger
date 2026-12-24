"""Schätzt, wie lange Kern und optionale Teile jedes Notebooks dauern.

Die Schätzung ersetzt weder einen Probelauf noch die Erfahrung des Trainers. Sie
zeigt, ob der Kern nach Änderungen noch in die Zeitfenster passt.

Modell (Minuten):
- Text: Wörter der Markdown-Zellen / 120 Wörter pro Minute, mal 1,3 für die
  Erklärung in eigenen Worten; eingeklappte Blöcke (``<details>``) zählen nicht
- 1 pro Code-Zelle (Vorführen und Ausgabe besprechen)
- eine Kurzübung: die Minuten aus der Überschrift ("(5 Minuten)"), sonst 3;
  ihre Lösungszellen zählen nicht extra
- ein Schritt des Kursprojekts, den der Trainer vorführt: die Minuten aus
  "**Live-Coding (15 Minuten)", samt dem Text in derselben Zelle
Fragen der Teilnehmenden sind nicht enthalten; die Fenster lassen Raum dafür.
Zellen mit dem Tag ``optional`` und Abschnitte, deren ``##``- oder
``###``-Überschrift auf "(optional)" endet, zählen als Vertiefung, nicht zum
Kern. Endet der Titel des Notebooks (``#``) darauf, ist das ganze Notebook
Vertiefung.

Der Übungsblock "Ü" (``exercises_01_04.ipynb``) hat eine feste Dauer: Wer nicht
fertig wird, macht später weiter. Er zählt deshalb mit seinem Zeitfenster.

Modul 12 ist kein Notebook, sondern ``tests/README.md``. Dort zählt jeder
Absatz wie eine Markdown-Zelle und jeder Codeblock außer ``text`` (Ausgaben)
wie eine Code-Zelle; Abschnitte mit "(optional)" in der Überschrift zählen
als Vertiefung. Die Beispiele stehen in Testdateien: Startet ein Codeblock
eine Datei ``tests/test_NN_*.py`` oder ``tests/demo_failures.py`` zum ersten
Mal, zählt die Datei zusätzlich wie eine Code-Zelle: Ihre Tests sind Vorlagen
eines Musters, der Trainer erklärt eines davon.

Aufruf: ``uv run python tools/duration.py``
"""

import re
from pathlib import Path

import nbformat

ROOT = Path(__file__).resolve().parent.parent
SOLUTIONS_DIR = ROOT / "notebooks" / "solutions"
TESTS_GUIDE = ROOT / "tests" / "README.md"
TESTS_MODULE = "12"
OPTIONAL_TAG = "optional"
FENCE = re.compile(r"^```(\w*)\n.*?^```\n", re.DOTALL | re.MULTILINE)
DEMO_FILE = re.compile(r"tests/((?:test_\d\d_\w+|demo_failures)\.py)")
TEST_FUNCTION = re.compile(r"^\s*def test_", re.MULTILINE)

# Zeitfenster der Notebooks im Kursplan (Notebook 00), in Minuten. Tagesabschluss
# (je 15) ist kein Notebook. 06, 08, 09, 11 und 12 enthalten je 15 Minuten
# Kursprojekt. Tag 2 beginnt mit dem Übungsblock und endet nach rund 25 Minuten
# von 09; Tag 3 beginnt mit dem Rest von 09. 10 ist optional und hat kein Fenster.
# 13: Der Kern ist nur Abschnitt 4, der Rest des Fensters gehört dem optionalen
# Thema, das die Gruppe wählt.
SLOTS = {
    "00": 45,
    "01": 55,
    "02": 70,
    "03": 60,
    "04": 75,
    "05": 60,
    "06": 75,
    "07": 30,
    "08": 95,
    "09": 70,
    "10": 0,
    "11": 60,
    "12": 75,
    "13": 35,
    "14": 35,
}
EXERCISES_MODULE = "Ü"
EXERCISES_MINUTES = 30
WORDS_PER_MINUTE = 120
EXPLANATION_FACTOR = 1.3
MINUTES_PER_CODE_CELL = 1
MINUTES_PER_TASK = 3
TASK_MARKER = "**Kurzübung"
PROJECT_TASK = re.compile(r"^\*\*Live-Coding \((\d+) Minuten\)", re.MULTILINE)


def markdown_minutes(source: str) -> float:
    if project_task := PROJECT_TASK.search(source):
        return int(project_task.group(1))
    if source.lstrip().startswith(TASK_MARKER):
        stated = re.search(r"\((\d+) Minuten\)", source)
        return int(stated.group(1)) if stated else MINUTES_PER_TASK
    visible = re.sub(r"<details>.*?</details>", " ", source, flags=re.DOTALL)
    words = re.findall(r"\w+", re.sub(r"<[^>]+>", " ", visible))
    return len(words) / WORDS_PER_MINUTE * EXPLANATION_FACTOR


def cell_minutes(cell: nbformat.NotebookNode) -> float:
    if cell.cell_type == "markdown":
        return markdown_minutes(cell.source)
    if "solution" in cell.metadata.get("tags", []):
        return 0
    return MINUTES_PER_CODE_CELL


def notebook_minutes(path: Path) -> tuple[float, float]:
    """Returns core and optional minutes of a notebook."""
    cells = nbformat.read(path, as_version=4).cells
    title = cells[0].source.partition("\n")[0]
    if title.endswith("(optional)"):
        return 0.0, sum(notebook_part_minutes(cells))
    return notebook_part_minutes(cells)


def notebook_part_minutes(cells: list[nbformat.NotebookNode]) -> tuple[float, float]:
    """Returns core and optional minutes, split by headings and tags."""
    core = optional = 0.0
    in_task = in_optional = section_optional = False
    for cell in cells:
        minutes = cell_minutes(cell)
        if cell.cell_type == "markdown":
            heading = cell.source.partition("\n")[0]
            if heading.startswith("## "):
                in_optional = section_optional = heading.endswith("(optional)")
            elif heading.startswith("### "):
                in_optional = section_optional or heading.endswith("(optional)")
            in_task = cell.source.lstrip().startswith(TASK_MARKER)
        elif in_task:
            minutes = 0  # code of a task is inside the task's minutes
        if in_optional or OPTIONAL_TAG in cell.metadata.get("tags", []):
            optional += minutes
        else:
            core += minutes
    return core, optional


def guide_blocks(text: str) -> list[tuple[str, str]]:
    """Splits Markdown into ("markdown", paragraph) and (language, code) blocks."""
    text = re.sub(r"<details>.*?</details>", " ", text, flags=re.DOTALL)
    blocks = []
    position = 0
    for fence in FENCE.finditer(text):
        prose = text[position : fence.start()]
        blocks += [("markdown", part) for part in prose.split("\n\n") if part.strip()]
        blocks.append((fence.group(1), fence.group(0)))
        position = fence.end()
    rest = text[position:]
    blocks += [("markdown", part) for part in rest.split("\n\n") if part.strip()]
    return blocks


def demo_minutes(path: Path) -> float:
    """Minutes to walk through a demo test file.

    The tests in a demo file are blueprints of one pattern: the trainer explains
    one of them and the rest show the pattern. So a file counts like one code
    cell, whatever the number of its tests.
    """
    source = path.read_text(encoding="utf-8")
    return MINUTES_PER_CODE_CELL if TEST_FUNCTION.search(source) else 0


def guide_minutes(path: Path) -> tuple[float, float]:
    """Returns core and optional minutes of a Markdown guide like tests/README.md."""
    core = optional = 0.0
    in_task = in_optional = False
    shown: set[str] = set()
    for kind, source in guide_blocks(path.read_text(encoding="utf-8")):
        if kind == "markdown":
            if source.lstrip().startswith("#"):
                in_optional = "(optional)" in source.strip().splitlines()[0]
            minutes = markdown_minutes(source)
            in_task = source.lstrip().startswith(TASK_MARKER)
        elif kind == "text" or in_task:
            minutes = 0  # output, or code inside the task's minutes
        else:
            minutes = MINUTES_PER_CODE_CELL
            for name in DEMO_FILE.findall(source):
                if name not in shown:
                    shown.add(name)
                    minutes += demo_minutes(path.parent / name)
        if in_optional:
            optional += minutes
        else:
            core += minutes
    return core, optional


def module_sources() -> list[tuple[str, Path]]:
    notebooks = [(p.name[:2], p) for p in SOLUTIONS_DIR.glob("[0-9]*.ipynb")]
    return sorted([*notebooks, (TESTS_MODULE, TESTS_GUIDE)])


def main() -> None:
    print(f"{'Modul':7}{'Kern':>6}{'Fenster':>9}{'Reserve':>9}{'Vertiefung':>12}")
    total_core = total_slot = 0.0
    for module, path in module_sources():
        if module not in SLOTS:
            continue
        if path.suffix == ".ipynb":
            core, optional = notebook_minutes(path)
        else:
            core, optional = guide_minutes(path)
        slot = SLOTS[module]
        total_core += core
        total_slot += slot
        print(f"{module:7}{core:6.0f}{slot:9d}{slot - core:9.0f}{optional:12.0f}")
    minutes = EXERCISES_MINUTES
    total_core += minutes
    total_slot += minutes
    print(f"{EXERCISES_MODULE:7}{minutes:6d}{minutes:9d}{0:9d}{0:12d}")
    print(
        f"{'Summe':7}{total_core:6.0f}{total_slot:9.0f}{total_slot - total_core:9.0f}"
    )
    print("Alle Werte sind Schätzungen, bis ein Probelauf sie misst.")


if __name__ == "__main__":
    main()
