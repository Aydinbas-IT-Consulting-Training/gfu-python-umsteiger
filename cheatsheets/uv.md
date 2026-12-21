# Spickzettel: uv

uv verwaltet Python-Versionen, Projekte, Abhängigkeiten, Skripte und Werkzeuge. Alle Befehle laufen in PowerShell, im Terminal von VS Code genauso. Ausführlich: https://docs.astral.sh/uv/

## Neues Projekt

| Aufgabe | Befehl |
| --- | --- |
| Projekt mit src-Layout und Befehl anlegen | `uv init --package mein_projekt` |
| in den Projektordner wechseln | `cd mein_projekt` |
| Paket hinzufügen | `uv add requests` |
| Paket mit Mindestversion | `uv add "requests>=2.32"` |
| Werkzeug nur für die Entwicklung | `uv add --dev pytest ruff ty` |
| Paket entfernen | `uv remove requests` |
| Umgebung `.venv` auf den Stand von `uv.lock` bringen | `uv sync` |
| Programm starten (Befehl aus `[project.scripts]`) | `uv run mein_projekt` |
| Datei oder Modul starten | `uv run python main.py`, `uv run python -m mein_projekt` |
| Tests, Formatieren, Linten, Typen prüfen | `uv run pytest`, `uv run ruff format`, `uv run ruff check`, `uv run ty check` |

`uv run` prüft vor jedem Start, ob `.venv` zu `pyproject.toml` und `uv.lock` passt, und bringt sie bei Bedarf auf Stand. Aktivieren musst du die Umgebung nicht.

Was ins Repository gehört: `pyproject.toml`, `uv.lock`, `.python-version`, `src/`, `tests/`. Nicht hinein: `.venv/` (steht schon in der `.gitignore`, die `uv init` anlegt).

## Bestehendes Projekt

| Aufgabe | Befehl |
| --- | --- |
| Repository geklont, Umgebung anlegen | `uv sync` |
| Abhängigkeiten anzeigen | `uv tree` |
| alle Pakete auf die neuesten erlaubten Versionen | `uv lock --upgrade`, dann `uv sync` |
| nur ein Paket aktualisieren | `uv lock --upgrade-package requests` |
| Programm in einem anderen Ordner starten | `uv run --directory pfad\zum\projekt mein_projekt` |

## Einzelnes Skript mit Abhängigkeiten

Für ein Skript ohne Projekt stehen die Abhängigkeiten als Kommentarblock in der Datei selbst (PEP 723):

```powershell
uv init --script wetter.py
uv add --script wetter.py requests
uv run wetter.py
```

`uv add --script` trägt das Paket in den Block am Anfang der Datei ein:

```python
# /// script
# requires-python = ">=3.15"
# dependencies = [
#     "requests>=2.32",
# ]
# ///
```

`uv run wetter.py` legt dafür eine eigene Umgebung an. Wer die Datei bekommt, braucht nur uv. Ein Paket nur für einen Aufruf: `uv run --with rich python skript.py`.

## Werkzeuge ohne Projekt

| Aufgabe | Befehl |
| --- | --- |
| Werkzeug einmal ausführen | `uvx ruff check .` |
| Werkzeug dauerhaft installieren | `uv tool install ruff` |
| installierte Werkzeuge anzeigen, aktualisieren | `uv tool list`, `uv tool upgrade --all` |

## Python-Versionen

| Aufgabe | Befehl |
| --- | --- |
| installierte und verfügbare Versionen | `uv python list` |
| Version installieren | `uv python install 3.15` |
| Version fürs Projekt festlegen (`.python-version`) | `uv python pin 3.15` |
| einmal mit einer anderen Version starten | `uv run --python 3.14 python main.py` |

## Häufige Probleme

| Problem | Lösung |
| --- | --- |
| `uv` wird nach der Installation nicht gefunden | Terminal schließen und neu öffnen, in VS Code ein neues Terminal |
| `ModuleNotFoundError` | Paket mit `uv add` eintragen; Programm mit `uv run` starten, nicht mit `python` allein |
| Notebook findet ein Paket nicht | in VS Code oben rechts den Kernel `.venv` des Projekts wählen; nach `uv add` den Kernel neu starten |
| `Failed to spawn: pytest` | pytest fehlt im Projekt: `uv add --dev pytest` |
| Projekt nach `git pull` kaputt | `uv sync` |
| Zertifikatsfehler hinter einem Firmen-Proxy | Zertifikate des Systems nehmen: `uv sync --system-certs`, dauerhaft mit `$env:UV_SYSTEM_CERTS = "true"` |
| Kein Internet über den Proxy | `$env:HTTPS_PROXY = "http://proxy.firma.de:8080"` |
| Projektordner samt `.venv` kopiert, `uv run pytest` testet noch das Original | in der Kopie `uv sync --reinstall` |
| `.venv` durcheinander | Ordner `.venv` löschen, `uv sync` legt ihn neu an |
| uv selbst aktualisieren | `uv self update` (nur bei Installation mit dem Installationsskript von astral.sh) |
