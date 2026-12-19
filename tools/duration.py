"""Schätzt, wie lange Kern und optionale Teile jedes Notebooks dauern.

Die Schätzung ersetzt weder einen Probelauf noch die Erfahrung des Trainers. Sie
zeigt, ob der Kern nach Änderungen noch in die Zeitfenster passt.

Modell (Minuten):
- Text: Wörter der Markdown-Zellen / 120 Wörter pro Minute, mal 1,3 für die
  Erklärung in eigenen Worten; eingeklappte Blöcke (``<details>``) zählen nicht
- 1 pro Code-Zelle (Vorführen und Ausgabe besprechen)
- eine Kurzübung: die Minuten aus der Überschrift ("(5 Minuten)"), sonst 3;
  ihre Lösungszellen zählen nicht extra
Fragen der Teilnehmenden sind nicht enthalten; die Fenster lassen Raum dafür.
Zellen mit dem Tag ``optional`` zählen als Vertiefung, nicht zum Kern.

Aufruf: ``uv run python tools/duration.py``
"""

import re
from pathlib import Path

import nbformat

SOLUTIONS_DIR = Path(__file__).resolve().parent.parent / "loesungen"
OPTIONAL_TAG = "optional"

# Zeitfenster der Notebooks im Kursplan (Notebook 00), in Minuten. Tagesabschluss
# (je 15) und Projektblock (90, Ordner projekt/) sind keine Notebooks.
SLOTS = {
    "00": 45,
    "01": 55,
    "02": 70,
    "03": 60,
    "04": 70,
    "05": 60,
    "06": 60,
    "07": 25,
    "08": 85,
    "09": 75,
    "10": 65,
    "11": 55,
    "12": 55,
    "13": 35,
    "14": 30,
}
WORDS_PER_MINUTE = 120
EXPLANATION_FACTOR = 1.3
MINUTES_PER_CODE_CELL = 1
MINUTES_PER_TASK = 3
TASK_MARKER = "**Kurzübung"


def markdown_minutes(source: str) -> float:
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


def main() -> None:
    print(f"{'Modul':7}{'Kern':>6}{'Fenster':>9}{'Reserve':>9}{'Vertiefung':>12}")
    total_core = total_slot = 0.0
    for path in sorted(SOLUTIONS_DIR.glob("[0-9]*.ipynb")):
        module = path.name[:2]
        if module not in SLOTS:
            continue
        core = optional = 0.0
        in_task = False
        for cell in nbformat.read(path, as_version=4).cells:
            minutes = cell_minutes(cell)
            if cell.cell_type == "markdown":
                in_task = cell.source.lstrip().startswith(TASK_MARKER)
            elif in_task:
                minutes = 0  # code of a task is inside the task's minutes
            if OPTIONAL_TAG in cell.metadata.get("tags", []):
                optional += minutes
            else:
                core += minutes
        slot = SLOTS[module]
        total_core += core
        total_slot += slot
        print(f"{module:7}{core:6.0f}{slot:9d}{slot - core:9.0f}{optional:12.0f}")
    print(
        f"{'Summe':7}{total_core:6.0f}{total_slot:9.0f}{total_slot - total_core:9.0f}"
    )
    print("Alle Werte sind Schätzungen, bis ein Probelauf sie misst.")


if __name__ == "__main__":
    main()
