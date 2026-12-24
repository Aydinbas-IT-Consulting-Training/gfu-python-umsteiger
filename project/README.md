# Kursprojekt `supportbot`

`supportbot` ist ein kleiner Support-Bot für die Kommandozeile. Er beantwortet Fragen nach festen Regeln: Kommt ein Stichwort wie `passwort` in der Frage vor, gibt er die passende Antwort aus. Er braucht kein Netz, kein Sprachmodell und keinen Schlüssel.

Du legst das Projekt in Notebook 05 selbst an. Im Abschnitt „Kursprojekt“ am Ende der Notebooks 06, 08, 09 und 11 (in Teil 12 am Ende von `tests/README.md`) bauen wir den Bot live mit dem Stoff des Notebooks um; Schritt 10 gehört zum optionalen Notebook 10. Du kannst in deinem Projekt mitcoden oder zusehen. In Notebook 07 kommen ruff und ty ins Projekt; ab da prüfen wir jeden Schritt mit `uv run ruff check`, `uv run ty check` und `uv run pytest`. Für jeden Schritt liegt hier ein fertiger Stand als eigenes uv-Projekt: zum Nachlesen, zum Wiedereinsteigen beim Mitcoden oder um den Schritt nach dem Kurs selbst zu programmieren, ausgehend vom Stand davor. In `step_05` und `step_06` fehlen ruff und ty noch; `uv add --dev ruff ty` fügt sie hinzu.

## Einen Stand starten (Windows, PowerShell)

Kopiere den Ordner aus dem Kursordner in deinen Benutzerordner, hier `step_12`. `<Kursordner>` steht für den Ordner, in dem du den Kurs geöffnet hast:

```powershell
Copy-Item -Recurse <Kursordner>\project\step_12 ~\supportbot_12
cd ~\supportbot_12
uv sync --reinstall
uv run supportbot --help
uv run pytest
```

Den Zielordner darf es noch nicht geben, sonst legt `Copy-Item` die Kopie als Unterordner darin an; `~\supportbot` ist dein Projekt aus Notebook 05.

`uv sync` legt die Umgebung `.venv` an und installiert das Projekt und seine Werkzeuge (pytest, ab `step_08` auch ruff und ty). `--reinstall` ist nötig, falls der Stand im Kursordner schon einmal lief: Dann wird seine `.venv` mitkopiert, und `uv run pytest` testet ohne `--reinstall` den Code im Kursordner statt deiner Kopie. Öffne den Ordner danach in VS Code mit *File > Open Folder*.

Bis Schritt 09 beantwortet `uv run supportbot` eine Frage, in Schritt 10 Fragen, bis du `tschüss` eingibst. Ab Schritt 11 hat der Bot Unterbefehle:

```powershell
uv run supportbot ask "Wie ändere ich mein Passwort?"
uv run supportbot chat
```

`ask` beantwortet die eine Frage, `chat` Fragen bis `tschüss`.

## Die Schritte

| Ordner | Notebook | Was dazukommt |
| --- | --- | --- |
| `step_05` | 05 Projektaufbau | Projekt mit uv, Paket `supportbot`, Stichwörter und Antworten in einem dict, zwei Tests |
| `step_06` | 06 Fehler | Antworten aus `answers.txt`, eigene Ausnahme `AnswerFileError`, Logging mit loguru, eingebaute Antworten als Ersatz |
| `step_08` | 08 Objekte und Klassen | jede Antwort ein Objekt der Dataclass `Answer` (frozen) mit der Methode `matches()` |
| `step_09` | 09 Vererbung und Protocol | Antwortquellen hinter dem Protocol `AnswerSource`: `DictSource`, `FileSource`, die erste, die klappt, gewinnt |
| `step_10` | 10 Iteratoren, Generatoren, Dekoratoren (optional) | Generator `questions()` für ein Gespräch bis `tschüss`, Dekorator `logged` |
| `step_11` | 11 Standardbibliothek | Antworten aus `answers.json` mit `pathlib` und `json`, Unterbefehle `ask` und `chat` mit `argparse` |
| `step_12` | 12 pytest (`tests/README.md`) | Tests mit Fixtures, `parametrize`, `pytest.raises` und `tmp_path` |
| `next_steps.md` | freiwillig | Aufgaben zum Weiterbauen |
| `next_steps_solution` | freiwillig | eine mögliche Lösung: Unterbefehle `list` und `stats`, Zählung in `chat`, neue Antworten, Tests |
