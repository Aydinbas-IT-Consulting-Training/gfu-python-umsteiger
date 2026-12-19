# supportbot: Lösung des Projektblocks

Eine mögliche Lösung der Pflicht- und Soll-Aufgaben des Projektblocks, aufgebaut auf `schritt_12`:

- `list` gibt alle Stichwörter sortiert aus (`keywords()` in `answers.py`).
- `answers.json` beantwortet zusätzlich Fragen zu `app` und `support`.
- `chat` meldet am Ende, wie viele Fragen ohne Antwort blieben.
- `stats <log>` zählt, welche Stichwörter die Fragen eines Chat-Protokolls beantworten (`stats.py`); `--unanswered` listet die Fragen ohne Antwort.
- `tests/test_stats.py` testet die neuen Funktionen.

```powershell
uv run supportbot list
uv run supportbot stats chatlog.txt --unanswered
uv run pytest
```
