# Kursprojekt `supportbot`

`supportbot` ist ein kleiner Support-Bot für die Kommandozeile. Er beantwortet Fragen nach festen Regeln: Kommt ein Stichwort wie `passwort` in der Frage vor, gibt er die passende Antwort aus. Er braucht kein Netz, kein Sprachmodell und keinen Schlüssel.

Du legst das Projekt in Notebook 05 selbst an. Ab Notebook 06 baut der optionale Abschnitt „Kursprojekt“ am Ende jedes Notebooks (in Teil 12 am Ende von `tests/README.md`) den Bot um einen Schritt aus, mit dem Thema des Notebooks. Für jeden Schritt liegt hier ein fertiger Stand als eigenes uv-Projekt. Hast du einen Schritt ausgelassen, machst du mit dem Stand davor weiter; der Projektblock an Tag 3 beginnt mit `schritt_12`.

## Einen Stand starten (Windows, PowerShell)

Kopiere den Ordner aus dem Kursordner in deinen Benutzerordner, hier `schritt_12`. `<Kursordner>` steht für den Ordner, in dem du den Kurs geöffnet hast:

```powershell
Copy-Item -Recurse <Kursordner>\projekt\schritt_12 ~\supportbot
cd ~\supportbot
uv sync
uv run supportbot --help
uv run pytest
```

`uv sync` legt die Umgebung `.venv` an und installiert pytest und das Projekt. Hast du schon einen Ordner `~\supportbot` aus Notebook 05, nimm einen anderen Namen, etwa `~\supportbot_12`. Öffne den Ordner danach in VS Code mit *File > Open Folder*.

Bis Schritt 09 beantwortet `uv run supportbot` eine Frage, in Schritt 10 Fragen, bis du `tschüss` eingibst. Ab Schritt 11 hat der Bot Unterbefehle:

```powershell
uv run supportbot ask "Wie ändere ich mein Passwort?"
uv run supportbot chat
```

`ask` beantwortet die eine Frage, `chat` Fragen bis `tschüss`.

## Die Schritte

| Ordner | Notebook | Was dazukommt |
| --- | --- | --- |
| `schritt_05` | 05 Projektaufbau | Projekt mit uv, Paket `supportbot`, Stichwörter und Antworten in einem Dict, zwei Tests |
| `schritt_06` | 06 Fehler | Antworten aus `answers.txt`, eigene Ausnahme `AnswerFileError`, Logging, eingebaute Antworten als Ersatz |
| `schritt_08` | 08 Objekte und Klassen | jede Antwort ein Objekt der Dataclass `Answer` (frozen) mit der Methode `matches()` |
| `schritt_09` | 09 Vererbung und Protocol | Antwortquellen hinter dem Protocol `AnswerSource`: `DictSource`, `FileSource`, die erste, die klappt, gewinnt |
| `schritt_10` | 10 Iteratoren, Generatoren, Dekoratoren | Generator `questions()` für ein Gespräch bis `tschüss`, Dekorator `logged` |
| `schritt_11` | 11 Standardbibliothek | Antworten aus `answers.json` mit `pathlib` und `json`, Unterbefehle `ask` und `chat` mit `argparse` |
| `schritt_12` | 12 pytest (`tests/README.md`) | Tests mit Fixtures, `parametrize`, `pytest.raises` und `tmp_path`; Startstand des Projektblocks |
| `projektblock.md` | Projektblock (Tag 3) | die Aufgaben des Projektblocks |
| `loesung_projektblock` | Projektblock (Tag 3) | eine mögliche Lösung: Unterbefehle `list` und `stats`, Zählung in `chat`, neue Antworten, Tests |
