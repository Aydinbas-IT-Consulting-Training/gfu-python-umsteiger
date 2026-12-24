# Python für Umsteiger (GFU s2659)

Kursmaterial zur GFU-Schulung [Python für Umsteiger](https://www.gfu.net/s2659): drei Tage Python für Menschen, die schon programmieren, mit vielen Vergleichen zu Java.
Begleitbuch: Naomi Ceder, *The Quick Python Book*, 4. Auflage, Manning 2025. Zum Weiterlesen: Luciano Ramalho, *Fluent Python*, 2. Auflage, O'Reilly 2022.

## Einrichtung (Windows)

1. VS Code mit den Erweiterungen **Python**, **Jupyter** und **Ruff** und [uv](https://docs.astral.sh/uv/getting-started/installation/) sind auf den Kursrechnern installiert. Auf dem eigenen Rechner installierst du beides vorher.
2. Repository herunterladen, auf einem der beiden Wege:
   - ohne Git: auf der GitHub-Seite des Repositorys *Code → Download ZIP* wählen und die ZIP-Datei entpacken,
   - mit Git:

     ```powershell
     git clone https://github.com/Aydinbas-IT-Consulting-Training/gfu-python-umsteiger.git
     ```

3. Den Ordner in VS Code öffnen (*File > Open Folder*) und ein Terminal öffnen: Menü *Terminal > New Terminal*. Das Terminal startet im Kursordner. Dort ausführen:

   ```powershell
   uv sync
   ```

   uv installiert dabei Python 3.15 (siehe `.python-version`) und alle Pakete in den Ordner `.venv`.
4. Ein Notebook aus `notebooks/` öffnen und oben rechts den Kernel `.venv` auswählen.

Auf einem Windows-Rechner mit ARM-Prozessor (etwa Snapdragon) startet der Typprüfer ty erst, wenn die Visual-C++-Laufzeit installiert ist:

```powershell
winget install --id Microsoft.VCRedist.2015+.arm64 -e
```

## Inhalt

| Nr. | Notebook | Tag |
| --- | --- | --- |
| 00 | Einstieg: Ablauf, Notebooks in VS Code, ein erstes Programm | 1 |
| 01 | Grundlagen: Zahlen, Text, Wahrheitswerte, None, Operatoren | 1 |
| 02 | Collections: list, tuple, dict, set | 1 |
| 03 | Kontrollfluss: Bedingungen, Schleifen, Comprehensions | 1 |
| 04 | Funktionen | 1 |
| Ü | Übungen zu 01 bis 04: kleine Funktionen schreiben, Fehler in fertigem Code finden ([notebooks/exercises_01_04.ipynb](notebooks/exercises_01_04.ipynb)) | 2 |
| 05 | Projektaufbau: Module, Pakete, uv, src-Layout | 2 |
| 06 | Fehler und Ausnahmen, Kontextmanager, Debugger, Logging mit loguru | 2 |
| 07 | Werkzeuge: ruff und ty | 2 |
| 08 | Objekte und Klassen: Namen und Referenzen, Klassen, Properties, Dataclasses | 2 |
| 09 | Vererbung und Protocol, Komposition | 2 und 3 |
| 10 | Iteratoren, Generatoren, Dekoratoren (optional) | nach 09 |
| 11 | Standardbibliothek: Dateien, JSON, argparse; optional Datum, Counter, re | 3 |
| 12 | Testen mit pytest, im Terminal und in VS Code (kein Notebook: [tests/README.md](tests/README.md)) | 3 |
| 13 | Ausblick: Daten mit pandas, SQLite und Excel | 3 |
| 14 | Abschluss: Glossar Java → Python, nächste Schritte | 3 |
| V | Vertiefung (optional): Logging im Betrieb mit loguru (kein Notebook: [logging-loguru/README.md](logging-loguru/README.md)) | nach 06 |

Geübt wird direkt nach jedem Abschnitt mit einer Kurzübung, die in wenigen Minuten gelöst ist. Lösungen liegen im Ordner `notebooks/solutions/`. Durch den Kurs zieht sich ein Projekt, der `supportbot`: In Notebook 05 legst du ihn an, am Ende von 06, 08, 09, 11 und 12 bauen wir ihn live mit dem neuen Stoff um, zum Mitcoden oder Zusehen (Ordner `project/`; ein weiterer Schritt gehört zum optionalen Notebook 10), ab 07 geprüft mit ruff und ty. Aufgaben zum freiwilligen Weiterbauen stehen in [project/next_steps.md](project/next_steps.md).

## Ordner

```
notebooks/       Notebooks für Teilnehmende, Übungen leer
  solutions/     dieselben Notebooks mit Lösungen
src/             Paket weather, der Code, den Teil 12 testet
tests/           Teil 12: Tests mit pytest, Anleitung in tests/README.md
cheatsheets/     Kurzreferenzen zum Nachschlagen, etwa uv
logging-loguru/  Vertiefung (optional): Logging im Betrieb mit loguru, Skripte und Anleitung
project/         Kursprojekt supportbot: ein fertiger Stand je Schritt, Aufgaben zum Weiterbauen mit Lösung
assets/          Grafiken der Notebooks (draw.io-Quelle und PNG)
tools/           Hilfsskripte für die Pflege des Materials
```

## Material pflegen

Die Notebooks in `notebooks/solutions/` sind die Quelle; die Notebooks direkt in `notebooks/`
werden daraus erzeugt und nie von Hand bearbeitet. Lösungszellen tragen den Tag `solution`, Zellen mit absichtlichem Fehler
den Tag `raises-exception`. Optionale Vertiefung trägt „(optional)“ in der Überschrift oder
den Tag `optional`.

```bash
uv run python tools/lint_notebooks.py            # Code der Lösungen formatieren und prüfen (ruff)
uv run python tools/check_notebooks.py           # alle Lösungen ausführen
uv run python tools/make_exercises.py            # Teilnehmer-Notebooks aus den Lösungen erzeugen
uv run python tools/make_exercises.py --check    # prüfen, ob sie aktuell sind
uv run python tools/duration.py                  # geschätzte Dauer je Notebook gegen den Zeitplan
uv run python tools/export_assets.py             # Grafiken in assets/ nach PNG exportieren
uv run pytest                                    # Tests in tests/ (Teil 12)
```

Die Grafiken liegen als draw.io-Quelle in `assets/` (`<Notebook-Nr>_<thema>.drawio`), daneben die
exportierte PNG. Zum Bearbeiten braucht man die [draw.io-Desktop-App](https://www.drawio.com); ändere
die `.drawio`, nicht die PNG.
