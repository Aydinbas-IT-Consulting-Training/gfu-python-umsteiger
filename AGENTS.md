# Hinweise für Coding-Agenten

## Kursfokus

- Zielgruppe: Menschen, die bereits programmieren, überwiegend in Java, und Python für ihre Arbeit brauchen. Das Vorwissen in Python reicht von keinem bis zu etwas; einzelne kommen aus Datenbanken und Skripten (SQL, Shell).
- Tempo normal bis schnell: Grundlagen im Schnelldurchlauf über den Vergleich mit Java, Tiefe bei dem, was in Python anders ist (Namen, Objekte und Referenzen, Idiome, Projektaufbau, Objektorientierung, Tests).
- Dauer: 3 Tage, je 09:00 bis 16:00 mit 1 h Mittagspause, online. Der Kern passt in rund 330 Minuten pro Tag; was nicht hineinpasst, ist optionale Vertiefung (Tag `optional`).
- Themenauswahl: Ein Thema kommt hinein, wenn Python-Code es im Alltag nutzt (gemessen, etwa mit der Code-Suche auf GitHub), nicht weil Java es hat oder Java-Leute es erwarten.
- Die Teilnehmenden sind erfahrene Programmierer: Was sie nach einem Hinweis selbst nachschlagen können, bleibt ein Hinweis oder optional. Keine Kernzeit für Teilnehmende, die Teile verpasst haben; das Material ist zum Nacharbeiten vollständig.
- Ziel: Nach dem Kurs setzen die Teilnehmenden kleine Projekte selbstständig um, inklusive Projektaufbau mit uv, Modulen, Paketen und Tests.
- Übungen: nach jedem Abschnitt eine Kurzübung (Aha-Moment statt Drill, selten mehr als 2 bis 3 Zeilen; Formate wechseln: vorhersagen, Traceback lesen, Fehler finden, Zeilen ordnen, Java-Code übersetzen). Dazu ein fortlaufendes Kursprojekt, der `supportbot` (Ordner `project/`): in 05 legen es die Teilnehmenden selbst an, danach führt der Trainer am Ende von 06, 08, 09, 11 und 12 je einen Schritt von 15 Minuten im Kern als Live-Coding vor, der vorhandenen Code mit dem Stoff des Notebooks umschreibt (der Schritt in 10 ist optional wie das ganze Notebook; 11 beginnt mit `step_10` und fasst dessen Änderungen zusammen); in 07 kommen in 5 Minuten ruff und ty dazu (kein eigener Stand, enthalten ab `step_08`). Die Teilnehmenden coden freiwillig mit; die Schritte sind keine Übung und stehen als „**Live-Coding (15 Minuten).**“ in der Wir-Form. Jeder Schritt ist in 5 bis 6 Teilschritte zerlegt: vorn eine Übersichtstabelle (Schritt, Datei, was sich ändert), dann je Teilschritt eine Überschrift `### Schritt N: ...`, die Aufträge als kurze Punkte mit Verweis auf die Abschnitte des Notebooks, eine Zeile „**Prüfen:**“ mit einem echt gelaufenen Zwischenstand (Test rot oder grün, Meldung von ty, Ausgabe des Bots) und eingeklappt der vollständige Code genau dieses Teilschritts, mit jeder geänderten Funktion und jedem neuen Import. Vorgaben kopieren fertige `Copy-Item`-Befehle. Die Tests zu einem Schritt sind vorgegeben, in 12 entstehen sie live. Kein Projektblock am Ende; `project/next_steps.md` ist freiwillig.
- Präsentation: Die Teilnehmenden arbeiten in Jupyter-Notebooks in VS Code, der Trainer zeigt dasselbe Notebook. Keine Voilà-Ansicht, keine Folien aus den Notebooks.
- Rechner: Windows mit vorinstalliertem VS Code und uv. Befehle und Pfade müssen unter Windows (PowerShell) funktionieren.
- Sprache: Text Deutsch mit „du“; Code, Namen und Kommentare Englisch. Kein Anbietername in Notebooks und Kursinhalten (die README darf die Schulung nennen).
- Begriffe: Eine Variable ist ein **Name**, der eine **Referenz** auf ein Objekt hält; jedes Objekt hat einen **Referenzzähler**. Eine Zuweisung **bindet** einen Namen an ein Objekt (eingeführt am Anfang von Notebook 08; vorher stehen „Name“ und „Objekt“ im Alltagssinn). Beide Wörter kommen vor: „Name“ wie in der Python-Doku und in `NameError`, „Referenz“ für die Verbindung zum Objekt.
- Methodennamen sind keine eigenen Begriffe: Mit Artikel steht „Methode“ dabei, also „eine `__init__`-Methode“, nicht „ein `__init__`“. Ohne Artikel genügt der Name („`__init__` initialisiert das Objekt“).
- Java-Code in Markdown beginnt mit ` ```Java `, großes `J`: Mit ` ```java ` färbt VS Code den Code im Notebook falsch.
- Visualisieren: Jedes Konzept bekommt möglichst eine Grafik (Speicherbilder, Abläufe, Vergleiche). Quelle als `.drawio` in `assets/`, Name `<Notebook-Nr>_<thema>`, eingebunden als PNG mit Alternativtext, der den Inhalt beschreibt. Lösungsbilder stehen eingeklappt in `<details>`.
- Tabellen und Zusammenfassungen sind vollständig: Zeigt eine Zeile eine Form (leer, ein Element, Java-Gegenstück), zeigen alle vergleichbaren Zeilen sie auch.
- Hinweisboxen heben hervor, was sonst im Fließtext untergeht. Drei Arten: „☕ **Anders als in Java:**“ (blau, `#3b82f6`, `rgba(59, 130, 246, 0.12)`), „⚠️ **Achtung:**“ (orange, `#f59e0b`, `rgba(245, 158, 11, 0.12)`), „💡 **Tipp:**“ (grün, `#10b981`, `rgba(16, 185, 129, 0.12)`). Höchstens etwa eine je Abschnitt; die Box ersetzt den Satz im Text, statt ihn zu wiederholen, und nimmt keine Übung vorweg. In Notebooks als `<blockquote>`, die Leerzeilen darin sind nötig, sonst zeigt VS Code das Markdown als Rohtext; in README-Dateien als einfaches `>`-Zitat mit demselben Anfang.

  ```html
  <blockquote style="border-left: 5px solid #3b82f6; background: rgba(59, 130, 246, 0.12); padding: 0.5em 1em;">

  ☕ **Anders als in Java:** Text der Box.

  </blockquote>
  ```

- Stil: knapp und direkt. Nichts erklären, was man im Notebook sieht (wie viele Zellen, welche Zelle wozu gehört); Aufgaben sagen nur, was zu tun ist.

## Was der Kurs nicht ist

- Kein Data-Science-Kurs: numpy und pandas nur als Ausblick.
- Keine Webentwicklung: Django höchstens als Satz im Ausblick.
- Keine LLM- oder Chatbot-Frameworks.
- Kein Packaging, CI oder Deployment über uv, Projektaufbau und pytest hinaus.
- Keine Nebenläufigkeit (asyncio, Threads, Prozesse): nur als Hinweis unter „Nächste Schritte“.
- Kein Anfängertempo bei den Grundlagen.

Ausnahme: Am letzten Tag zeigt ein Ausblick 1 bis 2 Anwendungen aus der Praxis nach Wunsch der Gruppe (Datenbanken, Datenanalyse, Excel, ...).

## Aktueller Stand statt Geschichte

- Der Kurs zeigt nur den aktuellen Stand: Python 3.15 und das Werkzeug, das die Community heute für eine Aufgabe nimmt. Veraltetes wird weder gezeigt noch als Alternative behandelt, auch nicht „früher machte man ...“.
- Keine Versionsangaben, ab wann es ein Feature gibt („seit 3.10“), außer der Hinweis verhindert einen echten Fehler.
- Material aus Büchern oder älteren Kursen wird vor der Übernahme auf diesen Stand gebracht oder weggelassen.
- Werkzeug je Aufgabe (im Zweifel vor dem Schreiben den aktuellen Stand prüfen):

| Aufgabe | Werkzeug | nicht mehr zeigen |
| --- | --- | --- |
| Projekt, Abhängigkeiten, Python-Version | uv | pip, venv, poetry, pyenv, `setup.py` |
| Formatieren und Linten | ruff | black, isort, flake8, pylint |
| Tests | pytest | unittest |
| Klassen, die vor allem Daten halten | `dataclasses` | `namedtuple`, handgeschriebenes `__init__` |
| Daten zur Laufzeit prüfen (JSON, Eingaben) | pydantic | `isinstance`-Ketten |
| Pfade | `pathlib` | `os.path` |
| Text formatieren | f-Strings | `%`, `str.format()` |
| Typ-Hinweise | `list[int]`, `X \| None`, `def f[T]`, `type` | `typing.List`, `Optional`, `TypeVar` für einfache Fälle |
| Zeitzonen | `zoneinfo` | pytz |
| Logging, im ganzen Kurs (ab Notebook 06) und im Kursprojekt | loguru, Meldungen mit Platzhaltern `{}` | `logging` als eigenes Thema (nur ein Absatz in 06 zum Lesen von bestehendem Code), eigene Handler- und Formatter-Klassen |

## Arbeitsweise

- Notebooks nur in `notebooks/solutions/` bearbeiten; die Notebooks direkt in `notebooks/` erzeugt `tools/make_exercises.py` daraus. Links und Pfade in den Lösungen beginnen mit `../../` (etwa `../../assets/`), das Skript macht daraus `../`. Lösungszellen tragen den Tag `solution`, Zellen mit absichtlichem Fehler den Tag `raises-exception`.
- Vor jedem Commit:

  ```bash
  uv run python tools/lint_notebooks.py
  uv run python tools/check_notebooks.py --save
  uv run python tools/make_exercises.py
  uv run python tools/duration.py
  uv run python tools/export_assets.py && uv run python tools/export_assets.py --check
  uv run ruff format tools && uv run ruff check tools
  uv run pytest
  uv run ruff check src tests && uv run ruff format --check src tests
  ```

- Ausnahme Teil 12 (pytest): kein Notebook, sondern ein echtes Projekt im Kursordner, weil Tests in Dateien stehen und so laufen sollen wie im Beruf, mit dem Test-Explorer von VS Code. Code unter Test im Paket `src/weather/` (von `uv sync` installiert), Tests in `tests/`, Anleitung `tests/README.md` (Deutsch, Stil wie die Notebooks). Nur `test_*.py` wird gesammelt (`testpaths` in `pyproject.toml`); Startdateien der Kurzübungen heißen `exercise_*.py`, Lösungen `solution_*.py`, absichtlich rote Tests `demo_failures.py`. Jede pytest-Ausgabe in der Anleitung stammt aus einem echten Lauf. `tools/duration.py` zählt die Anleitung als Modul 12. Datei- und Ordnernamen dort Englisch.

- `notebooks/solutions/exercises_01_04.ipynb` ist der Übungsblock zu Beginn von Tag 2, 30 Minuten mit offenem Ende (was fehlt, bleibt zum Nacharbeiten): neun kleine Funktionen zum Schreiben, jede mit einer Prüfzelle aus `assert`-Zeilen, und drei fertige Funktionen, deren Prüfungen durchlaufen und die trotzdem einen Fehler haben. Nur Stoff aus 01 bis 04. `tools/duration.py` zählt den Block fest mit 30 Minuten.

- Notebook 10 (Iteratoren, Generatoren, Dekoratoren) ist als Ganzes optional, der Titel endet auf „(optional)“. Kein Kernteil darf seinen Stoff voraussetzen; Verweise darauf heißen „(Notebook 10, optional)“.

- Ebenso kein Notebook: die optionale Vertiefung `logging-loguru/` (Logging-Einstellungen gelten je Prozess und verhalten sich im Kernel anders). Nummerierte Skripte `NN_*.py`, Paket `shop/`, `exercise_*.py`, `solution_*.py`, Tests `test_*.py` mit `conftest.py`, Anleitung `logging-loguru/README.md`. Gestartet aus dem Kursordner, Tests mit Pfad (`uv run pytest logging-loguru/test_orders.py`); `testpaths` sammelt den Ordner nicht. Log-Dateien landen in `logging-loguru/logs/` (gitignored). Jede Ausgabe in der Anleitung stammt aus einem echten Lauf. `tools/duration.py` zählt den Ordner nicht.

- Die Lösungs-Notebooks in `notebooks/solutions/` enthalten ihre Ausgaben (`check_notebooks.py --save`, lokale Pfade ersetzt); die Teilnehmer-Notebooks enthalten keine. Große Ausgaben (Bilder, lange Tabellen) vermeiden, damit das Repo klein bleibt.
- Code-Zellen laufen möglichst für sich allein, in beliebiger Reihenfolge: Eine Zelle legt die Namen, die sie braucht, selbst an, statt sie aus einem früheren Abschnitt oder einer Übung zu holen. Ausnahmen: die direkt vorige Zelle, wenn sie dasselbe Beispiel fortsetzt, und Zellen, die genau diese Abhängigkeit zeigen (Zustand im Kernel). Dabei nicht ganze Beispiele wiederholen; lieber kleinere eigene Werte.
- Jede Zahl und jede Ausgabe im Text wurde im Notebook ausgeführt; jede Vorhersage-Aufgabe wurde im Interpreter geprüft.
- Beispiele und Text sind eigene Arbeit: keine Codebeispiele aus Büchern, keine kundenspezifischen Beispiele.
- Keine Foliensätze (pptx) ins Repo: das Repo wird mit Teilnehmenden geteilt.
