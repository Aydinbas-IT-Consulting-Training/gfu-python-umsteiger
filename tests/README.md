# 12 · Testen mit pytest

## Worum es geht

In Notebook 05 lief pytest in deinem Projekt einmal grün, in Notebook 11 hast du Dateien gelesen und geschrieben. Jetzt schreibst du die Tests selbst. pytest übernimmt in Python die Rolle von JUnit und braucht weniger Code: Ein Test ist eine Funktion, geprüft wird mit `assert`.

Tests stehen in Dateien, deshalb ist dieser Teil kein Notebook: Der Kursordner ist selbst ein uv-Projekt wie dein supportbot. Das Paket `weather` in `src/weather/` ist der Code, den du testest; uv hat es bei `uv sync` in `.venv` installiert. Die Beispiele stehen in den Dateien `test_01_*.py` bis `test_08_*.py`, mit Kommentaren. Zu jedem Abschnitt öffnest du die Datei, liest sie und startest sie im Terminal von VS Code im Kursordner (*Terminal > New Terminal*).

1. Ein erster Test
2. Wenn ein Test fehlschlägt
3. Tests auswählen
4. Ausnahmen prüfen
5. Tests in Klassen gruppieren
6. Fixtures
7. Viele Fälle mit parametrize
8. Eingebaute Fixtures: tmp_path, capsys, monkeypatch
9. Marker: skip, xfail und eigene Marker (optional)

**Lernziele**

- Du schreibst Tests als Funktionen oder in Klassen mit `assert` und liest den Bericht von pytest, wenn einer fehlschlägt.
- Du führst die Tests eines uv-Projekts im Terminal und in VS Code aus und wählst einzelne Tests aus.
- Du prüfst Ausnahmen mit `pytest.raises`, stellst Testdaten über Fixtures bereit und deckst viele Fälle mit `parametrize` ab.
- Du testest Dateien, Ausgaben und Code mit Netzwerkzugriff mit den eingebauten Fixtures von pytest.

## Was hier liegt

| Datei | Inhalt |
| --- | --- |
| `../src/weather/temperature.py` | Umrechnen, Frost, Messwerte lesen und ausgeben |
| `../src/weather/station.py` | Messwerte einer Wetterstation aus dem Netz laden |
| `test_01_assert.py` bis `test_08_markers.py` | die Beispiele, je Abschnitt eine Datei, zu Fixtures zwei |
| `conftest.py` | Fixture für alle Tests im Ordner |
| `demo_failures.py` | absichtlich rote Tests |
| `exercise_*.py` | Startdateien der Kurzübungen |
| `solution_*.py` | Lösungen der Kurzübungen |

pytest sammelt nur Dateien `test_*.py` und `*_test.py`. `demo_failures.py`, `exercise_*.py` und `solution_*.py` heißen absichtlich anders: Ein einfaches `uv run pytest` bleibt grün, und du startest sie, indem du die Datei angibst.

## 1. Ein erster Test

In JUnit steht ein Test als Methode mit `@Test` in einer Testklasse, geprüft wird mit `assertEquals`:

```Java
@Test
void freezingPoint() {
    assertEquals(32.0, Weather.toFahrenheit(0.0));
}
```

In pytest ist ein Test eine Funktion, deren Name mit `test` beginnt, in einer Datei `test_*.py`. Geprüft wird mit dem `assert` von Python, das jeden Ausdruck nimmt, der wahr oder falsch ist: Vergleiche, `in`, `not`, `isinstance()`. Listen, dicts und Mengen vergleicht `==` nach Wert. Öffne `test_01_assert.py` und starte sie; `-q` kürzt die Ausgabe:

```powershell
uv run pytest -q tests/test_01_assert.py
```

```text
....                                                                     [100%]
4 passed in 0.01s
```

Jeder Punkt steht für einen bestandenen Test. `assert` löst einen `AssertionError` aus, wenn der Ausdruck falsch ist; pytest zählt den Test dann als fehlgeschlagen.

> ☕ **Anders als in Java:** `assert` ist in Python von sich aus eingeschaltet, in Java läuft es erst mit der Option `-ea`.

**Kurzübung 1 (3 Minuten): Fehler finden.** pytest meldet für `exercise_01_frost.py` `no tests ran`, obwohl die Datei einen Test enthält. Korrigiere sie, bis pytest `1 passed` meldet.

```powershell
uv run pytest -q tests/exercise_01_frost.py
```

<details>
<summary>Auflösung</summary>

pytest sammelt Funktionen, deren Name mit `test` beginnt; `check_frost` übergeht es. Der Name übernimmt die Aufgabe von `@Test`. Lösung in `solution_01_frost.py`: `def test_frost():`.

Typischer Fehler: `frost_test` als Name. Für Dateien gilt `test_*.py` und `*_test.py`, für Funktionen zählt der Anfang des Namens.

</details>

## 2. Wenn ein Test fehlschlägt

`assertEquals` bekommt in JUnit erwarteten und tatsächlichen Wert als Argumente, damit es eine Meldung bauen kann. pytest schreibt beim Laden einer Testdatei jedes `assert` um und zeigt bei einem Fehlschlag die Werte im Ausdruck. `demo_failures.py` enthält vier rote Tests:

```powershell
uv run pytest -q tests/demo_failures.py
```

```text
FFFF                                                                     [100%]
================================== FAILURES ===================================
______________________________ test_daily_range _______________________________

    def test_daily_range():
>       assert daily_range([12.3, 18.1, 9.7]) == 8.4
E       assert 8.400000000000002 == 8.4
E        +  where 8.400000000000002 = daily_range([12.3, 18.1, 9.7])

tests\demo_failures.py:6: AssertionError
__________________________________ test_list __________________________________

    def test_list():
>       assert sorted([18.1, 9.7, 12.3]) == [9.7, 12.3, 18.0]
E       assert [9.7, 12.3, 18.1] == [9.7, 12.3, 18.0]
E         
E         At index 2 diff: 18.1 != 18.0
E         Use -v to get more diff

tests\demo_failures.py:10: AssertionError
__________________________________ test_dict __________________________________

    def test_dict():
        stations = {"Berlin": 2, "Hamburg": 1, "Munich": 4}
>       assert stations == {"Berlin": 2, "Hamburg": 3, "Munich": 4}
E       AssertionError: assert {'Berlin': 2,..., 'Munich': 4} == {'Berlin': 2,..., 'Munich': 4}
E         
E         Omitting 2 identical items, use -vv to show
E         Differing items:
E         {'Hamburg': 1} != {'Hamburg': 3}
E         Use -v to get more diff

tests\demo_failures.py:15: AssertionError
________________________________ test_message _________________________________

    def test_message():
        readings = []
>       assert readings, "the station sent no readings"
E       AssertionError: the station sent no readings
E       assert []

tests\demo_failures.py:20: AssertionError
=========================== short test summary info ===========================
FAILED tests/demo_failures.py::test_daily_range - assert 8.400000000000002 ==...
FAILED tests/demo_failures.py::test_list - assert [9.7, 12.3, 18.1] == [9.7, ...
FAILED tests/demo_failures.py::test_dict - AssertionError: assert {'Berlin': ...
FAILED tests/demo_failures.py::test_message - AssertionError: the station sen...
4 failed in 0.04s
```

- `>` markiert die Zeile, `E` die Werte. Bei Listen nennt pytest den ersten abweichenden Index, bei dicts nur die abweichenden Einträge.
- Ein Text hinter dem Komma, `assert ausdruck, "text"`, erscheint als Meldung.
- `8.400000000000002` liegt nicht an der Funktion, sondern an `float`: 18.1 und 9.7 haben keine exakte Darstellung im Binärsystem, genau wie bei `double` in Java.

JUnit vergleicht Fließkommazahlen mit einer Toleranz, `assertEquals(8.4, actual, 1e-9)`; in pytest steht der erwartete Wert in `pytest.approx`. Es lässt eine Abweichung von einem Millionstel des erwarteten Werts zu, vergleicht auch ganze Listen und nimmt mit `abs=` oder `rel=` eine eigene Toleranz. Beispiele in `test_02_approx.py`:

```powershell
uv run pytest -q tests/test_02_approx.py
```

**Kurzübung 2 (3 Minuten): Bericht lesen.** Der Test in `exercise_02_fever.py` schlägt fehl. Starte ihn und lies den Bericht: Liegt es an der Fließkommazahl oder am erwarteten Wert? Korrigiere den Test, bis pytest `1 passed` meldet.

```powershell
uv run pytest -q tests/exercise_02_fever.py
```

<details>
<summary>Auflösung</summary>

```text
E       assert 101.3 == 101.2 ± 1.0e-04
E         
E         comparison failed
E         Obtained: 101.3
E         Expected: 101.2 ± 1.0e-04
```

Der erwartete Wert ist falsch: 38,5 °C sind 101,3 °F. Die Toleranz von `approx` liegt bei einem Zehntausendstel, die Abweichung bei einem Zehntel. Lösung in `solution_02_fever.py`: `pytest.approx(101.3)`.

Typischer Fehler: `approx` als Rundung lesen. Es gleicht Rundungsfehler von `float` aus, keine falschen Erwartungen.

</details>

## 3. Tests auswählen

Ohne Argumente startet `uv run pytest` alle Tests unter `testpaths`, so steht es in `pyproject.toml` im Kursordner: `testpaths = ["tests"]`. Dein supportbot aus Notebook 05 ist genauso aufgebaut:

![Das uv-Projekt supportbot mit pyproject.toml, dem Paket src/supportbot mit __init__.py und answers.py und dem Ordner tests mit test_answers.py. uv run pytest durchsucht den Projektordner nach Dateien test_*.py und *_test.py, sammelt darin die Funktionen, deren Name mit test beginnt, führt sie aus und meldet das Ergebnis, zwei Punkte für zwei bestandene Tests. Die Testdatei importiert das Paket mit from supportbot.answers import answer.](../assets/12_sammeln.png)

```powershell
uv run pytest --no-header
```

```text
============================= test session starts =============================
collected 38 items

tests\test_01_assert.py ....                                             [ 10%]
tests\test_02_approx.py ...                                              [ 18%]
tests\test_03_raises.py ...                                              [ 26%]
tests\test_04_classes.py ....                                            [ 36%]
tests\test_05_fixtures.py ....                                           [ 47%]
tests\test_05_shared_fixtures.py ...                                     [ 55%]
tests\test_06_parametrize.py ..........                                  [ 81%]
tests\test_07_builtin_fixtures.py ...                                    [ 89%]
tests\test_08_markers.py ssx.                                            [100%]

================== 35 passed, 2 skipped, 1 xfailed in 0.08s ===================
```

`s` und `x` in der letzten Zeile erklärt Abschnitt 9. Die wichtigsten Aufrufe:

| Befehl | führt aus |
| --- | --- |
| `uv run pytest tests/test_01_assert.py` | die Tests einer Datei |
| `uv run pytest tests/test_01_assert.py::test_boiling_point` | einen Test |
| `uv run pytest -k frost` | die Tests, in deren Namen `frost` vorkommt |
| `uv run pytest -v` | alle Tests, jeden in einer eigenen Zeile mit seiner Kennung |
| `uv run pytest -x` | die Tests bis zum ersten Fehlschlag |
| `uv run pytest --lf` | die Tests, die im letzten Lauf fehlschlugen |
| `uv run pytest -s` | alle Tests, mit den Ausgaben von `print` |

Die Kennung eines Tests, `datei::funktion`, zeigt `-v`; du kannst sie pytest wieder als Argument geben. `--no-header` lässt die Kopfzeilen mit Versionen und Pfaden weg.

### Tests in VS Code

VS Code startet dieselben Tests über pytest. Der Kursordner bringt die Einstellung dafür mit, `.vscode/settings.json`:

```json
{
    "python.testing.pytestEnabled": true,
    "python.testing.unittestEnabled": false,
    "python.testing.pytestArgs": ["tests"]
}
```

In einem eigenen Projekt ohne diese Datei richtest du es einmal ein: Befehlspalette (`Strg+Umschalt+P`), *Python: Configure Tests*, dann *pytest* und den Ordner `tests` wählen.

- **Testing-Ansicht:** Das Kolben-Symbol in der Aktivitätsleiste links öffnet den Test Explorer. Er zeigt die Tests als Baum, Ordner, Datei, Klasse, Funktion, für `parametrize` jeden Fall einzeln. Die Pfeile oben starten alle Tests, die Pfeile neben einem Eintrag nur diesen.
- **Ein Test aus dem Editor:** Neben jeder Testfunktion steht am linken Rand ein grüner Pfeil. Ein Klick startet den Test, ein Rechtsklick bietet *Debug Test*: Der Test läuft im Debugger und hält an deinen Haltepunkten (Notebook 06).
- **Fehlschlag:** VS Code markiert die Zeile mit dem fehlgeschlagenen `assert` und öffnet darunter ein Fenster mit dem Bericht von pytest.

## 4. Ausnahmen prüfen

`to_fahrenheit` löst unter dem absoluten Nullpunkt einen `ValueError` aus. JUnit prüft das mit `assertThrows` und einem Lambda, pytest mit einem Kontextmanager (`with`, Notebook 06): Der Test besteht, wenn der Block die angegebene Ausnahme auslöst, auch eine Unterklasse davon. `match` sucht einen Text in ihrer Meldung, als regulären Ausdruck (Notebook 11). Mit `as error` steht die Ausnahme nach dem Block in `error.value`. Beispiele in `test_03_raises.py`:

```python
def test_below_absolute_zero():
    with pytest.raises(ValueError, match="absolute zero"):
        to_fahrenheit(-300)
```

```powershell
uv run pytest -q tests/test_03_raises.py
```

Löst der Block keine Ausnahme aus, schlägt der Test mit `Failed: DID NOT RAISE` fehl. Nimm den engsten Typ: `pytest.raises(Exception)` besteht bei jedem Fehler, auch bei einem Tippfehler im Test.

## 5. Tests in Klassen gruppieren

Gehören mehrere Tests zusammen, etwa alle zu einer Funktion, fasst du sie in einer Klasse zusammen. Anders als in JUnit braucht pytest keine: Der Normalfall ist eine Datei mit Funktionen, die Klasse ist ein Mittel zum Ordnen. pytest sammelt Klassen, deren Name mit `Test` beginnt, und darin die Methoden `test...`. Die Klasse braucht keine Basisklasse und darf keine `__init__`-Methode haben, sonst übergeht pytest sie und gibt eine Warnung aus. Wie in JUnit legt pytest für jeden Test ein neues Objekt der Klasse an, Tests teilen also keinen Zustand über `self`. Eine Fixture (Abschnitt 6) in der Klasse gilt nur für deren Tests. `test_04_classes.py`:

```powershell
uv run pytest -v --no-header tests/test_04_classes.py
```

```text
============================= test session starts =============================
collecting ... collected 4 items

tests/test_04_classes.py::TestToFahrenheit::test_freezing_point PASSED   [ 25%]
tests/test_04_classes.py::TestToFahrenheit::test_below_absolute_zero PASSED [ 50%]
tests/test_04_classes.py::TestReadings::test_daily_range PASSED          [ 75%]
tests/test_04_classes.py::TestReadings::test_has_frost PASSED            [100%]

============================== 4 passed in 0.01s ==============================
```

Die Kennung bekommt die Klasse als Teil, `datei::Klasse::methode`; `uv run pytest tests/test_04_classes.py::TestReadings` startet alle Tests einer Klasse. Im Test Explorer erscheint die Klasse als eigene Ebene.

## 6. Fixtures

In JUnit bereitet eine Methode mit `@BeforeEach` die Testdaten vor. In pytest heißt das Fixture: eine Funktion mit dem Dekorator `@pytest.fixture` (Dekoratoren: Notebook 08). Ein Test fordert sie an, indem er einen Parameter mit ihrem Namen hat; pytest ruft die Fixture auf und übergibt ihr Ergebnis. Ein Import ist nicht nötig. Aus `test_05_fixtures.py`:

```python
@pytest.fixture
def readings() -> list[float]:
    return [12.3, 18.1, 9.7, 15.0]


def test_daily_range(readings):
    assert daily_range(readings) == pytest.approx(8.4)
```

Muss nach dem Test aufgeräumt werden, etwa eine Verbindung geschlossen, steht in der Fixture `yield` (Notebook 10, optional) statt `return`: Der Code davor läuft vor dem Test, der Code danach räumt nach dem Test auf, also `@BeforeEach` und `@AfterEach` in einer Funktion. `-s` zeigt die Ausgaben von `print`, die pytest sonst zurückhält:

```powershell
uv run pytest -q -s tests/test_05_fixtures.py::test_query
```

```text
open connection
test uses connection
.close connection

1 passed in 0.00s
```

Der Code nach `yield` läuft auch, wenn der Test fehlschlägt. Der Punkt für den bestandenen Test steht vor `close connection`, weil pytest das Ergebnis meldet, bevor es aufräumt. Eine Fixture kann selbst Fixtures anfordern, über ihre Parameter wie ein Test; in der Datei baut `cold_readings` auf `readings` auf.

![Oben der Code der Fixture connection mit print vor und nach yield. Darunter ihr Ablauf für einen Test: Erstens läuft der Code der Fixture bis yield und gibt den Wert heraus. Zweitens läuft der Test mit diesem Wert als Argument. Drittens läuft der Code der Fixture nach yield, auch wenn der Test fehlgeschlagen ist. Für jeden weiteren Test, der die Fixture anfordert, beginnt der Ablauf von vorn.](../assets/12_fixture.png)

**Kurzübung 3 (3 Minuten): Ausgabe vorhersagen.** In `exercise_03_fresh.py` hängt `test_add_reading` einen Wert an die Liste aus der Fixture an. Besteht danach `test_count`? Schreib deine Vorhersage als Kommentar in die Datei, dann starte sie.

```powershell
uv run pytest -q tests/exercise_03_fresh.py
```

<details>
<summary>Auflösung</summary>

```text
..                                                                       [100%]
2 passed in 0.01s
```

Ja, beide bestehen. pytest ruft die Fixture für jeden Test neu auf, jeder Test bekommt eine eigene Liste, wie `@BeforeEach` in JUnit.

Typischer Fehler: Testdaten als Liste auf Modulebene ablegen statt in einer Fixture. Dann teilen sich alle Tests dieselbe Liste, und ein Test, der sie ändert, verfälscht die anderen.

</details>

### Gemeinsame Fixtures und Scope (optional)

Beispiele in `test_05_shared_fixtures.py`:

- **`conftest.py`:** Brauchen mehrere Testdateien dieselbe Fixture, steht sie in `tests/conftest.py`. pytest lädt die Datei selbst; `test_three_stations` bekommt `stations` ohne Import.
- **`scope`:** `@pytest.fixture(scope="module")` legt den Wert einmal für alle Tests der Datei an statt für jeden Test, für teure Vorbereitung wie eine Datenbank. `"session"` gilt für den ganzen Lauf. Die Tests teilen sich dann das Objekt.

```powershell
uv run pytest -q -s tests/test_05_shared_fixtures.py
```

```text
.load station list
..
3 passed in 0.01s
```

`load station list` erscheint einmal für zwei Tests.

## 7. Viele Fälle mit parametrize

JUnit führt eine Testmethode mit `@ParameterizedTest` für jede Zeile einer Quelle aus, etwa `@CsvSource`. pytest macht das mit `@pytest.mark.parametrize`: zuerst die Namen der Parameter in einem Text, dann eine Liste mit einem Tupel pro Fall. `test_06_parametrize.py` zeigt drei Formen: Tupel, Fälle mit eigenem Namen über `pytest.param(..., id="...")` und zwei Dekoratoren übereinander, die jede Kombination testen.

```powershell
uv run pytest -v --no-header tests/test_06_parametrize.py
```

```text
============================= test session starts =============================
collecting ... collected 10 items

tests/test_06_parametrize.py::test_to_fahrenheit[0-32] PASSED            [ 10%]
tests/test_06_parametrize.py::test_to_fahrenheit[100-212] PASSED         [ 20%]
tests/test_06_parametrize.py::test_to_fahrenheit[-40--40] PASSED         [ 30%]
tests/test_06_parametrize.py::test_to_fahrenheit[37.5-99.5] PASSED       [ 40%]
tests/test_06_parametrize.py::test_is_frost[just below] PASSED           [ 50%]
tests/test_06_parametrize.py::test_is_frost[zero] PASSED                 [ 60%]
tests/test_06_parametrize.py::test_low_is_frost_high_is_not[5--10] PASSED [ 70%]
tests/test_06_parametrize.py::test_low_is_frost_high_is_not[5--5] PASSED [ 80%]
tests/test_06_parametrize.py::test_low_is_frost_high_is_not[10--10] PASSED [ 90%]
tests/test_06_parametrize.py::test_low_is_frost_high_is_not[10--5] PASSED [100%]

============================= 10 passed in 0.01s ==============================
```

Aus drei Funktionen werden zehn Tests. In eckigen Klammern hängt pytest die Werte oder den Namen des Falls an. Schlägt ein Fall fehl, laufen die anderen trotzdem, und der Bericht nennt den Fall.

![Eine Testfunktion test_to_fahrenheit mit dem Dekorator parametrize und vier Fällen als Tupel: (0, 32), (100, 212), (-40, -40), (37.5, 99.5). pytest erzeugt daraus vier Tests mit den Kennungen test_to_fahrenheit[0-32], test_to_fahrenheit[100-212], test_to_fahrenheit[-40--40] und test_to_fahrenheit[37.5-99.5].](../assets/12_parametrize.png)

**Kurzübung 4 (4 Minuten): Java-Code übersetzen.** Schreib diesen JUnit-Test als pytest-Test in eine neue Datei `tests/test_frost_cases.py`. Ergebnis: `3 passed`, und im Test Explorer erscheinen drei Fälle.

```Java
@ParameterizedTest
@CsvSource({"-0.5, true", "0.0, false", "4.0, false"})
void frost(double celsius, boolean expected) {
    assertEquals(expected, Weather.isFrost(celsius));
}
```

<details>
<summary>Auflösung</summary>

Lösung in `solution_04_frost_cases.py`:

```python
@pytest.mark.parametrize(
    "celsius, expected",
    [(-0.5, True), (0.0, False), (4.0, False)],
)
def test_is_frost(celsius, expected):
    assert is_frost(celsius) == expected
```

Typischer Fehler: die Zeilen aus Java als Text übernehmen, `("-0.5", "true")`. JUnit wandelt die Texte in `double` und `boolean` um, pytest übergibt sie unverändert. `is_frost("-0.5")` meldet dann `TypeError: '<' not supported between instances of 'str' and 'int'`.

</details>

## 8. Eingebaute Fixtures: tmp_path, capsys, monkeypatch

pytest bringt Fixtures mit, die du wie eigene über den Parameternamen anforderst. Drei brauchst du ständig, Beispiele in `test_07_builtin_fixtures.py`:

| Fixture | liefert | in JUnit |
| --- | --- | --- |
| `tmp_path` | ein leeres Verzeichnis als `Path` (Notebook 11), für jeden Test ein eigenes | `@TempDir` |
| `capsys` | die Ausgabe von `print`: `capsys.readouterr().out` | `System.out` umleiten |
| `monkeypatch` | ersetzt für einen Test ein Attribut, eine Funktion oder eine Umgebungsvariable | Mockito |

`frost_warning` in `station.py` lädt Messwerte über das Netz. Der Test ersetzt `fetch_readings` im Modul `station` durch eine Funktion mit festen Werten; nach dem Test stellt pytest das Original wieder her:

```python
def test_frost_warning(monkeypatch):
    monkeypatch.setattr(station, "fetch_readings", lambda name: [3.0, -1.5])
    assert station.frost_warning("Berlin")
```

```powershell
uv run pytest -q tests/test_07_builtin_fixtures.py
```

Ersetzt wird der Name dort, wo der Code ihn nachschlägt: `frost_warning` sucht `fetch_readings` im Modul `station`. Für Ersatzobjekte, die Aufrufe mitzählen und prüfen, hat die Standardbibliothek `unittest.mock`.

## 9. Marker: skip, xfail und eigene Marker (optional)

Ein Marker ist ein Dekorator `@pytest.mark.<name>`, der einem Test eine Eigenschaft gibt. `test_08_markers.py`:

- `skip` überspringt einen Test immer, `skipif` nur, wenn die Bedingung wahr ist, hier ohne die Umgebungsvariable `ONLINE_TESTS`.
- `xfail` erwartet einen Fehlschlag, etwa für einen bekannten, noch offenen Fehler. Besteht der Test unerwartet, meldet pytest `XPASS`.
- Eigene Marker wie `slow` trägst du in `pyproject.toml` ein; `strict_markers = true` macht aus einem Tippfehler im Marker einen Fehler. `-m slow` wählt die markierten Tests aus, `-m "not slow"` alle anderen.

`-rsx` listet am Ende die übersprungenen und erwartet fehlgeschlagenen Tests mit Grund auf:

```powershell
uv run pytest -q -rsx tests/test_08_markers.py
```

```text
ssx.                                                                     [100%]
=========================== short test summary info ===========================
SKIPPED [1] tests\test_08_markers.py:11: station Munich is offline
SKIPPED [1] tests\test_08_markers.py:16: online tests are off
XFAIL tests/test_08_markers.py::test_empty_day_has_no_range - empty days are not handled yet
1 passed, 2 skipped, 1 xfailed in 0.05s
```

## Kursprojekt: Tests für den supportbot

Der letzte Schritt ändert nichts am Bot, nur an seinen Tests. Bisher prüft der Test für eine fehlende Datei mit `try`, `except` und `else`, kein Test liest eine JSON-Datei, und jede Frage an `answer()` hat einen eigenen Test. Das schreiben wir mit den Werkzeugen aus diesem Teil neu.

**Live-Coding (15 Minuten).** Zum Mitcoden brauchst du den Stand aus Notebook 11. Fehlt er dir, kopiere `project/step_11` wie in `project/README.md` beschrieben.

| Schritt | Test in `tests/test_answers.py` | Werkzeug |
| --- | --- | --- |
| 1 | fehlende Datei, neu geschrieben | `pytest.raises` |
| 2 | kaputtes JSON, neu | `tmp_path` |
| 3 | Antworten für die Tests | Fixture `answers` |
| 4 | Fragen an `answer()`, zusammengefasst | `parametrize` |
| 5 | Probe mit einem Fehler in `matches()` | |

Alle Befehle laufen im Terminal im Projektordner `supportbot`.

### Schritt 1: Die fehlende Datei

Den Test mit `try`/`except` schreiben wir mit `pytest.raises` neu (Abschnitt 4), mit einem fehlenden Pfad in `tmp_path`.

**Prüfen:** `uv run pytest` meldet `10 passed`.

<details>
<summary>Code zu Schritt 1</summary>

Oben in der Datei kommt `import pytest` dazu, `from pathlib import Path` fällt weg:

```python
import pytest

from supportbot.answers import Answer, AnswerFileError, answer, load_answers
```

Der Test:

```python
def test_missing_file_raises_answer_file_error(tmp_path):
    with pytest.raises(AnswerFileError, match="fehlt"):
        load_answers(tmp_path / "does_not_exist.json")
```

</details>

### Schritt 2: Kaputtes JSON

Ein neuer Test schreibt eine Datei mit dem Inhalt `{"passwort": "Konto",}` in `tmp_path` (Abschnitt 8) und erwartet einen `AnswerFileError`.

**Prüfen:** `uv run pytest` meldet `11 passed`, und im Projektordner entsteht keine neue Datei.

<details>
<summary>Code zu Schritt 2</summary>

```python
def test_broken_json_raises_answer_file_error(tmp_path):
    path = tmp_path / "answers.json"
    path.write_text('{"passwort": "Konto",}', encoding="utf-8")
    with pytest.raises(AnswerFileError, match="kein gültiges JSON"):
        load_answers(path)
```

</details>

### Schritt 3: Eine Fixture statt `SAMPLE`

Eine Fixture `answers` mit kurzen Texten ersetzt die Liste `SAMPLE` (Abschnitt 6). Die beiden Tests, die `SAMPLE` nutzen, bekommen sie als Parameter.

**Prüfen:** `uv run pytest` meldet weiter `11 passed`.

<details>
<summary>Code zu Schritt 3</summary>

```python
@pytest.fixture
def answers() -> list[Answer]:
    return [
        Answer("passwort", "Konto > Sicherheit"),
        Answer("rechnung", "Konto > Rechnungen"),
    ]


def test_keyword_is_found(answers):
    assert answer("Wie ändere ich mein Passwort?", answers) == "Konto > Sicherheit"


def test_unknown_question(answers):
    assert answer("Wie wird das Wetter?", answers) == "Dazu weiß ich noch nichts."
```

</details>

### Schritt 4: Ein Test für alle Fragen

Ein parametrisierter Test `test_answer` (Abschnitt 7) ersetzt die drei Tests, die je eine Frage prüfen: `test_keyword_is_found`, `test_unknown_question` und `test_matches_ignores_case`. Zwei Fragen kommen dazu: eine nach der Rechnung und die leere Frage.

**Prüfen:** ruff und ty melden nichts, pytest meldet `13 passed`:

```powershell
uv run ruff check
uv run ty check
uv run pytest
```

<details>
<summary>Code zu Schritt 4</summary>

```python
@pytest.mark.parametrize(
    "question, expected",
    [
        ("Wie ändere ich mein Passwort?", "Konto > Sicherheit"),
        ("PASSWORT vergessen", "Konto > Sicherheit"),
        ("Wo ist die Rechnung vom Mai?", "Konto > Rechnungen"),
        ("Wie wird das Wetter?", "Dazu weiß ich noch nichts."),
        ("", "Dazu weiß ich noch nichts."),
    ],
)
def test_answer(answers, question, expected):
    assert answer(question, answers) == expected
```

</details>

### Schritt 5: Finden die Tests einen Fehler?

- In `matches()` in `src/supportbot/answers.py` nehmen wir das `.lower()` weg. `uv run pytest` meldet `3 failed, 10 passed`, und die Kennungen nennen die drei Fragen.
- Danach machen wir die Änderung rückgängig.

**Prüfen:** `uv run pytest` meldet wieder `13 passed`.

<details>
<summary>Der fertige Stand <code>project/step_12</code> geht weiter</summary>

`tests/conftest.py` stellt dort die Fixtures für alle Testdateien bereit, auch `answers`. `answers_file` fordert selbst die Fixture `tmp_path` an, über einen Parameter wie ein Test:

```python
@pytest.fixture
def answers_file(tmp_path) -> Path:
    path = tmp_path / "answers.json"
    data = {"lieferung": "Konto > Bestellungen"}
    path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    return path
```

</details>

### Der fertige Stand (optional)

Die Tests des fertigen Stands startest du aus dem Kursordner mit `--directory`, wie in Notebook 06. Beim ersten Lauf legt uv in `project/step_12` eine eigene `.venv` an, das dauert einen Moment:

```powershell
uv run -q --directory project/step_12 pytest --no-header
```

```text
============================= test session starts =============================
collected 19 items

tests\test_answers.py .........                                          [ 47%]
tests\test_chat.py .....                                                 [ 73%]
tests\test_sources.py .....                                              [100%]

============================= 19 passed in 0.03s ==============================
```

19 Tests in drei Dateien, alle bestanden. Ideen zum Weiterbauen: ein Test, der festhält, dass `Lieferadresse` nicht zum Stichwort `lieferung` passt, die Grenze der Stichwortsuche; oder ein Test für `main()` mit `capsys`.

## Das Wichtigste in Kürze

| JUnit | pytest |
| --- | --- |
| Methode mit `@Test` in einer Testklasse | Funktion `test...` in einer Datei `test_*.py`, bei Bedarf in einer Klasse `Test...` |
| `assertEquals`, `assertTrue`, ... | `assert` |
| `assertEquals(a, b, 1e-9)` | `assert b == pytest.approx(a)` |
| `assertThrows` | `with pytest.raises(E, match=...)` |
| `@BeforeEach`, `@AfterEach` | Fixture mit `yield` |
| `@BeforeAll` | Fixture mit `scope="module"` oder `"session"` |
| `@ParameterizedTest` | `@pytest.mark.parametrize` |
| `@TempDir` | Fixture `tmp_path` |
| Mockito | Fixture `monkeypatch`, `unittest.mock` |
| `@Disabled` | `@pytest.mark.skip` |
| `mvn test` | `uv run pytest` |

- Schlägt ein Test fehl, zeigt pytest die Werte im `assert`, bei Listen und dicts die Abweichung.
- Im Projekt liegt der Code in `src/`, die Tests in `tests/`. Eine Kennung `datei::Klasse::funktion` oder `-k` wählt Tests aus; in VS Code startest du sie im Test Explorer oder über den grünen Pfeil.
- Eine Fixture fordert ein Test über einen Parameter mit ihrem Namen an und bekommt frische Daten, jeder Test eigene.

Zum Nachlesen: Die Dokumentation von pytest beginnt mit „Get Started“ und erklärt in den „How-to guides“ Fixtures, `parametrize`, `monkeypatch` und Marker im Detail: https://docs.pytest.org. Testen in VS Code: https://code.visualstudio.com/docs/python/testing

## Als Nächstes

Notebook 13 zeigt einen Ausblick auf Anwendungen aus der Praxis. Der supportbot ist jetzt ein kleines Kommandozeilen-Werkzeug mit Tests; Aufgaben zum Weiterbauen stehen in [project/next_steps.md](../project/next_steps.md).
