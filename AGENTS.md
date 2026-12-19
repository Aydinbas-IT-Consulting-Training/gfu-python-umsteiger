# Hinweise für Coding-Agenten

## Kursfokus

- Zielgruppe: Menschen, die bereits programmieren, überwiegend in Java, und Python für ihre Arbeit brauchen. Das Vorwissen in Python reicht von keinem bis zu etwas; einzelne kommen aus Datenbanken und Skripten (SQL, Shell).
- Tempo normal bis schnell: Grundlagen im Schnelldurchlauf über den Vergleich mit Java, Tiefe bei dem, was in Python anders ist (Namen und Referenzen, Idiome, Projektaufbau, Objektorientierung, Tests).
- Dauer: 3 Tage, je 09:00 bis 16:00 mit 1 h Mittagspause, online. Der Kern passt in rund 330 Minuten pro Tag; was nicht hineinpasst, ist optionale Vertiefung (Tag `optional`).
- Ziel: Nach dem Kurs setzen die Teilnehmenden kleine Projekte selbstständig um, inklusive Projektaufbau mit uv, Modulen, Paketen und Tests.
- Übungen: nach jedem Abschnitt eine Kurzübung (Aha-Moment statt Drill, selten mehr als 2 bis 3 Zeilen; Formate wechseln: vorhersagen, Traceback lesen, Fehler finden, Zeilen ordnen, Java-Code übersetzen). Dazu ein Kursprojekt: Aufbau an Tag 2, Projektblock an Tag 3 (Ordner `projekt/`).
- Präsentation: Die Teilnehmenden arbeiten in Jupyter-Notebooks in VS Code, der Trainer zeigt dasselbe Notebook. Keine Voilà-Ansicht, keine Folien aus den Notebooks.
- Rechner: Windows mit vorinstalliertem VS Code und uv. Befehle und Pfade müssen unter Windows (PowerShell) funktionieren.
- Sprache: Text Deutsch mit „du“; Code, Namen und Kommentare Englisch. Kein Anbietername in Notebooks und Kursinhalten (die README darf die Schulung nennen).

## Was der Kurs nicht ist

- Kein Data-Science-Kurs: numpy und pandas nur als Ausblick.
- Keine Webentwicklung: Django höchstens als Satz im Ausblick.
- Keine LLM- oder Chatbot-Frameworks.
- Kein Packaging, CI oder Deployment über uv, Projektaufbau und pytest hinaus.
- Keine Nebenläufigkeit (asyncio, Threads, Prozesse): nur als Hinweis unter „Nächste Schritte“.
- Kein Anfängertempo bei den Grundlagen.

Ausnahme: Am letzten Tag zeigt ein Ausblick 1 bis 2 Anwendungen aus der Praxis nach Wunsch der Gruppe (Datenbanken, Datenanalyse, Excel, ...).

## Arbeitsweise

- Notebooks nur in `loesungen/` bearbeiten; `notebooks/` wird mit `tools/make_exercises.py` daraus erzeugt. Lösungszellen tragen den Tag `solution`, Zellen mit absichtlichem Fehler den Tag `raises-exception`.
- Vor jedem Commit:

  ```bash
  uv run python tools/lint_notebooks.py
  uv run python tools/check_notebooks.py
  uv run python tools/make_exercises.py
  uv run python tools/duration.py
  uv run ruff format tools && uv run ruff check tools
  ```

- Jede Zahl und jede Ausgabe im Text wurde im Notebook ausgeführt; jede Vorhersage-Aufgabe wurde im Interpreter geprüft.
- Beispiele und Text sind eigene Arbeit: keine Codebeispiele aus Büchern, keine kundenspezifischen Beispiele.
- Keine Foliensätze (pptx) ins Repo: das Repo wird mit Teilnehmenden geteilt.
