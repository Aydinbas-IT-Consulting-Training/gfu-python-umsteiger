# Spickzettel: pytest

pytest findet und startet die Tests eines Projekts. Alle Befehle laufen in PowerShell im Projektordner, im Terminal von VS Code genauso. Ausführlich: https://docs.pytest.org

## Einrichten

```powershell
uv init --package mein_projekt
cd mein_projekt
uv add --dev pytest
```

Der Code liegt in `src/mein_projekt/`, die Tests in `tests/`. Weil `uv init --package` das Projekt in `.venv` installiert, importieren die Tests es wie jedes andere Paket: `from mein_projekt.core import parse`. In `pyproject.toml`:

```toml
[tool.pytest]
testpaths = ["tests"]
```

## Tests schreiben

| Aufgabe | Code |
| --- | --- |
| Test | Funktion `def test_...():` in einer Datei `test_*.py` |
| prüfen | `assert result == 42` |
| Fließkommazahl | `assert total == pytest.approx(8.4)` |
| Ausnahme erwarten | `with pytest.raises(ValueError, match="negative"):` |
| Ausnahme ansehen | `with pytest.raises(ValueError) as error:`, danach `error.value` |
| Testdaten bereitstellen | Funktion mit `@pytest.fixture`, Test bekommt sie als Parameter gleichen Namens |
| aufräumen nach dem Test | in der Fixture `yield` statt `return`, Code danach räumt auf |
| Fixture für mehrere Dateien | in `tests/conftest.py` |
| viele Fälle | `@pytest.mark.parametrize("text, expected", [("a", 1), ("bb", 2)])` |
| Test überspringen | `@pytest.mark.skip(reason="...")`, `@pytest.mark.skipif(sys.platform == "win32", reason="...")` |

## Eingebaute Fixtures

| Fixture | liefert |
| --- | --- |
| `tmp_path` | ein leeres Verzeichnis als `Path`, für jeden Test ein eigenes |
| `capsys` | die Ausgabe von `print`: `capsys.readouterr().out` |
| `monkeypatch` | ersetzt für einen Test Attribute, Umgebungsvariablen, Eingaben: `monkeypatch.setenv("API_KEY", "x")` |

## Starten

| Aufgabe | Befehl |
| --- | --- |
| alle Tests | `uv run pytest` |
| kurz, ein Zeichen pro Test | `uv run pytest -q` |
| jeder Test in einer Zeile | `uv run pytest -v` |
| eine Datei | `uv run pytest tests/test_core.py` |
| ein Test | `uv run pytest tests/test_core.py::test_parse` |
| Tests, deren Name ein Wort enthält | `uv run pytest -k parse` |
| bis zum ersten Fehlschlag | `uv run pytest -x` |
| nur die zuletzt fehlgeschlagenen | `uv run pytest --lf` |
| zuletzt fehlgeschlagene zuerst, dann der Rest | `uv run pytest --ff` |
| Ausgaben von `print` zeigen | `uv run pytest -s` |
| kürzerer Bericht bei Fehlschlägen | `uv run pytest --tb=short` |
| Debugger beim Fehlschlag | `uv run pytest --pdb` |
| die 5 langsamsten Tests | `uv run pytest --durations=5` |

## In VS Code

- Einmal je Projekt: Befehlspalette (`Strg+Umschalt+P`), *Python: Configure Tests*, *pytest*, Ordner `tests`.
- Das Kolben-Symbol in der Aktivitätsleiste öffnet den Test Explorer: alle Tests als Baum, mit Pfeilen zum Starten.
- Neben jeder Testfunktion im Editor startet ein Pfeil am linken Rand den Test; ein Rechtsklick darauf bietet *Debug Test*.

## Häufige Probleme

| Problem | Lösung |
| --- | --- |
| `no tests ran` | Dateiname beginnt nicht mit `test_` oder Funktionsname nicht mit `test` |
| `ModuleNotFoundError` für das eigene Paket | Projekt mit `uv init --package` anlegen; bei Code ohne Paket im Projektordner `pythonpath = ["."]` unter `[tool.pytest]` |
| `Failed to spawn: pytest` | pytest fehlt im Projekt: `uv add --dev pytest` |
| `import file mismatch` | zwei Testdateien mit gleichem Namen in verschiedenen Ordnern: eine umbenennen |
| pytest sammelt Tests aus fremden Ordnern | `testpaths = ["tests"]` unter `[tool.pytest]` |
| Test besteht allein, aber nicht im ganzen Lauf | Tests teilen sich Daten auf Modulebene; Daten in eine Fixture verschieben |
| Vergleich von Fließkommazahlen schlägt fehl | `pytest.approx` statt `==` |
| VS Code zeigt keine Tests | unten rechts den Interpreter `.venv` des Projekts wählen, dann *Python: Configure Tests* |
