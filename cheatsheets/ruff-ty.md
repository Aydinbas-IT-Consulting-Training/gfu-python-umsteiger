# Spickzettel: ruff und ty

ruff formatiert und prüft den Code (Linter), ty prüft die Typ-Hinweise. Beide kommen vom selben Team wie uv. Alle Befehle laufen in PowerShell im Projektordner. Ausführlich: https://docs.astral.sh/ruff/ und https://docs.astral.sh/ty/

## Einrichten

```powershell
uv add --dev ruff ty
```

In `pyproject.toml`, die Einstellungen des Kurses:

```toml
[tool.ruff]
line-length = 88

[tool.ruff.lint]
select = ["E4", "E7", "E9", "F", "I"]
```

## Formatieren

| Aufgabe | Befehl |
| --- | --- |
| alle Dateien formatieren | `uv run ruff format` |
| eine Datei | `uv run ruff format src/mein_projekt/core.py` |
| Änderungen nur anzeigen | `uv run ruff format --diff` |
| nur prüfen, ob alles formatiert ist | `uv run ruff format --check` |

## Prüfen mit ruff check

| Aufgabe | Befehl |
| --- | --- |
| alle Dateien prüfen | `uv run ruff check` |
| eine Zeile je Meldung | `uv run ruff check --output-format concise` |
| Meldungen mit `[*]` beheben | `uv run ruff check --fix` |
| auch Korrekturen, die das Verhalten ändern können | `uv run ruff check --fix --unsafe-fixes` |
| eine Regel erklären | `uv run ruff rule F401` |
| Regelgruppe einmal dazunehmen | `uv run ruff check --extend-select N` |
| Meldungen zählen | `uv run ruff check --statistics` |
| bei jeder Änderung neu prüfen | `uv run ruff check --watch` |

Regelgruppen dauerhaft dazunehmen, unter `[tool.ruff.lint]`:

| Gruppe | prüft |
| --- | --- |
| `N` | Namen nach PEP 8 |
| `UP` | veraltete Schreibweisen, etwa `typing.List` statt `list` |
| `B` | häufige Fehlerquellen, etwa veränderliche Default-Argumente |
| `SIM` | Code, der sich einfacher schreiben lässt |

```toml
[tool.ruff.lint]
select = ["E4", "E7", "E9", "F", "I"]
extend-select = ["N", "UP", "B"]
```

Eine Meldung in einer Zeile bewusst zulassen: `import os  # noqa: F401`. Immer mit Regel-Code, sonst unterdrückt der Kommentar alle Meldungen in dieser Zeile.

## Typen prüfen mit ty

| Aufgabe | Befehl |
| --- | --- |
| Projekt prüfen | `uv run ty check` |
| eine Datei | `uv run ty check src/mein_projekt/core.py` |
| eine Zeile je Meldung | `uv run ty check --output-format concise` |
| bei jeder Änderung neu prüfen | `uv run ty check --watch` |
| auch Warnungen als Fehler werten | `uv run ty check --error-on-warning` |

Eine Meldung in einer Zeile bewusst zulassen: `# ty: ignore[invalid-explicit-return]`, mit der Regel aus der Meldung in eckigen Klammern.

## In VS Code

- Erweiterungen *Ruff* und *ty* von Astral installieren: Meldungen erscheinen schon beim Tippen, unterstrichen im Editor und in der Ansicht *Problems*.
- Formatieren beim Speichern, in `.vscode/settings.json`:

```json
{
    "[python]": {
        "editor.defaultFormatter": "charliermarsh.ruff",
        "editor.formatOnSave": true
    }
}
```

## Häufige Probleme

| Problem | Lösung |
| --- | --- |
| `Failed to spawn: ruff` oder `ty` | fehlt im Projekt: `uv add --dev ruff ty` |
| ruff sortiert die Importe nicht | `I` in `select` aufnehmen, dann `uv run ruff check --fix` |
| `ruff format` warnt: `rule may cause conflicts when used with the formatter` | die genannte Regel, etwa `COM812`, aus `select` nehmen oder unter `ignore` eintragen |
| ty findet ein installiertes Paket nicht | `uv sync`; in VS Code den Interpreter `.venv` des Projekts wählen |
| ty meldet einen Fehler, der zur Laufzeit nie auftritt | Typ-Hinweis genauer machen; nur als letzter Schritt `# ty: ignore[regel]` |
| ty startet unter Windows auf ARM nicht (Code `3221225781`) | Visual-C++-Laufzeit installieren: `winget install --id Microsoft.VCRedist.2015+.arm64 -e` |
