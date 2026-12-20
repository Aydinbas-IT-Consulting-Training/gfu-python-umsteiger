# 12 · Testen mit pytest

## Worum es geht

In Notebook 05 lief pytest in deinem Projekt einmal grün, in Notebook 11 hast du Dateien gelesen und geschrieben. Jetzt schreibst du die Tests selbst. pytest übernimmt in Python die Rolle von JUnit und braucht weniger Code: Ein Test ist eine Funktion, geprüft wird mit `assert`.

Tests stehen in Dateien, deshalb ist dieser Teil kein Notebook: Der Kursordner ist selbst ein uv-Projekt wie dein supportbot. Das Paket `weather` in `src/weather/` ist der Code, den du testest; uv hat es bei `uv sync` in `.venv` installiert. Die Tests liegen in `tests/` und importieren das Paket wie jedes andere, `from weather.temperature import to_fahrenheit`.

Alle Befehle startest du im Terminal von VS Code im Kursordner (*Terminal → Neues Terminal*).

1. Ein erster Test
2. Wenn ein Test fehlschlägt
3. Tests auswählen, im Terminal und in VS Code
4. Ausnahmen prüfen
5. Fixtures
6. Viele Fälle mit parametrize
7. Dateien testen mit tmp_path

**Lernziele**

- Du schreibst Tests als Funktionen mit `assert` und liest den Bericht von pytest, wenn einer fehlschlägt.
- Du führst die Tests eines uv-Projekts im Terminal und in VS Code aus und wählst einzelne Tests aus.
- Du prüfst Ausnahmen mit `pytest.raises` und stellst Testdaten über Fixtures bereit.
- Du deckst viele Fälle mit einer parametrisierten Testfunktion ab und testest Dateizugriffe mit `tmp_path`.

## Was hier liegt

| Datei | Inhalt |
| --- | --- |
| `../src/weather/temperature.py` | der Code, den du testest |
| `test_01_first.py` | ein erster Test |
| `test_02_approx.py` | Fließkommazahlen mit `pytest.approx` |
| `test_03_raises.py` | Ausnahmen mit `pytest.raises` |
| `test_04_fixtures.py` | Fixtures, `yield`, eine Fixture aus `conftest.py` |
| `conftest.py` | Fixture für alle Tests im Ordner |
| `test_05_parametrize.py` | viele Fälle mit `parametrize` |
| `test_06_files.py` | Dateien mit `tmp_path` |
| `demo_failures.py` | ein absichtlich roter Test |
| `exercise_*.py` | Startdateien der Kurzübungen |
| `solution_*.py` | Lösungen der Kurzübungen |

pytest sammelt nur Dateien `test_*.py` und `*_test.py`. `demo_failures.py`, `exercise_*.py` und `solution_*.py` heißen absichtlich anders: Ein einfaches `uv run pytest` bleibt grün, und du startest sie, indem du die Datei angibst.

## 1. Ein erster Test

Getestet wird das Modul `src/weather/temperature.py`:

```python
from pathlib import Path

ABSOLUTE_ZERO = -273.15


def to_fahrenheit(celsius: float) -> float:
    if celsius < ABSOLUTE_ZERO:
        raise ValueError(f"below absolute zero: {celsius}")
    return celsius * 9 / 5 + 32


def is_frost(celsius: float) -> bool:
    return celsius < 0


def daily_range(readings: list[float]) -> float:
    return max(readings) - min(readings)


def read_readings(path: Path) -> list[float]:
    lines = path.read_text(encoding="utf-8").splitlines()
    return [float(line) for line in lines if line.strip()]
```

In JUnit steht ein Test als Methode in einer Testklasse:

```java
class WeatherTest {
    @Test
    void freezingPoint() {
        assertEquals(32.0, Weather.toFahrenheit(0.0));
    }
}
```

In pytest ist ein Test eine Funktion, deren Name mit `test` beginnt, in einer Datei `test_*.py`. Klasse und Annotation entfallen, geprüft wird mit dem `assert` von Python. `test_01_first.py`:

```python
from weather.temperature import to_fahrenheit


def test_freezing_point():
    assert to_fahrenheit(0) == 32


def test_boiling_point():
    assert to_fahrenheit(100) == 212
```

`uv run pytest` startet pytest in der Kursumgebung, `-q` kürzt die Ausgabe:

```powershell
uv run pytest -q tests/test_01_first.py
```

```text
..                                                                       [100%]
2 passed in 0.00s
```

Jeder Punkt steht für einen bestandenen Test, darunter steht die Summe. `assert ausdruck` löst einen `AssertionError` aus, wenn der Ausdruck falsch ist; pytest zählt den Test dann als fehlgeschlagen. Anders als in Java, wo `assert` erst mit der Option `-ea` läuft, ist `assert` in Python von sich aus eingeschaltet.

| Aufgabe | JUnit | pytest |
| --- | --- | --- |
| Test | Methode mit `@Test` in einer Testklasse | Funktion `test...` in einer Datei `test_*.py` |
| Prüfen | `assertEquals`, `assertTrue`, ... | `assert` |
| Starten | Maven, Gradle oder IDE | `uv run pytest` oder VS Code |
| Ausnahme erwarten | `assertThrows` | `pytest.raises` (Abschnitt 4) |
| Vorbereitung je Test | `@BeforeEach` | Fixture (Abschnitt 5) |
| Viele Fälle | `@ParameterizedTest` | `@pytest.mark.parametrize` (Abschnitt 6) |
| Temporäres Verzeichnis | `@TempDir` | Fixture `tmp_path` (Abschnitt 7) |

**Kurzübung 1 (3 Minuten): Fehler finden.** pytest meldet für `exercise_01_frost.py` `no tests ran`, obwohl die Datei einen Test enthält. Korrigiere sie, bis pytest `1 passed` meldet.

```powershell
uv run pytest -q tests/exercise_01_frost.py
```

```text

no tests ran in 0.00s
```

<details>
<summary>Auflösung</summary>

pytest sammelt Funktionen, deren Name mit `test` beginnt; `check_frost` übergeht es. Der Name übernimmt die Aufgabe von `@Test`. Lösung in `solution_01_frost.py`:

```python
def test_frost():
    assert is_frost(-1)
```

Typischer Fehler: `frost_test` als Name. Für Dateien gilt `test_*.py` und `*_test.py`, für Funktionen zählt der Anfang des Namens.

</details>

## 2. Wenn ein Test fehlschlägt

`assertEquals` in JUnit bekommt erwarteten und tatsächlichen Wert als Argumente, damit es eine Meldung bauen kann. pytest schreibt beim Laden einer Testdatei jedes `assert` um und zeigt bei einem Fehlschlag die Werte im Ausdruck. `demo_failures.py` prüft die Spanne zwischen höchstem und niedrigstem Messwert:

```python
def test_daily_range():
    assert daily_range([12.3, 18.1, 9.7]) == 8.4
```

```powershell
uv run pytest -q tests/demo_failures.py
```

```text
F                                                                        [100%]
=================================== FAILURES ===================================
_______________________________ test_daily_range _______________________________

    def test_daily_range():
>       assert daily_range([12.3, 18.1, 9.7]) == 8.4
E       assert 8.400000000000002 == 8.4
E        +  where 8.400000000000002 = daily_range([12.3, 18.1, 9.7])

tests/demo_failures.py:6: AssertionError
=========================== short test summary info ============================
FAILED tests/demo_failures.py::test_daily_range - assert 8.400000000000002 ==...
1 failed in 0.01s
```

Der Bericht markiert die Zeile mit `>` und zeigt darunter die Werte: `daily_range` hat `8.400000000000002` geliefert. Das liegt nicht an der Funktion, sondern an `float`: 18.1 und 9.7 haben keine exakte Darstellung im Binärsystem, genau wie bei `double` in Java. JUnit vergleicht dafür mit einer Toleranz, `assertEquals(8.4, actual, 1e-9)`; in pytest steht der erwartete Wert in `pytest.approx`. `test_02_approx.py`:

```python
import pytest

from weather.temperature import daily_range


def test_daily_range():
    assert daily_range([12.3, 18.1, 9.7]) == pytest.approx(8.4)
```

```powershell
uv run pytest -q tests/test_02_approx.py
```

```text
.                                                                        [100%]
1 passed in 0.01s
```

`approx` lässt eine Abweichung von einem Millionstel des erwarteten Werts zu. Ganze Zahlen und Text vergleichst du weiter mit `==`.

**Kurzübung 2 (3 Minuten): Bericht lesen.** Der Test in `exercise_02_fever.py` schlägt fehl. Starte ihn und lies den Bericht: Liegt es an der Fließkommazahl oder am erwarteten Wert? Korrigiere den Test, bis pytest `1 passed` meldet.

```powershell
uv run pytest -q tests/exercise_02_fever.py
```

<details>
<summary>Auflösung</summary>

```text
F                                                                        [100%]
=================================== FAILURES ===================================
__________________________________ test_fever __________________________________

    def test_fever():
>       assert to_fahrenheit(38.5) == pytest.approx(101.2)
E       assert 101.3 == 101.2 ± 1.0e-04
E         
E         comparison failed
E         Obtained: 101.3
E         Expected: 101.2 ± 1.0e-04

tests/exercise_02_fever.py:7: AssertionError
=========================== short test summary info ============================
FAILED tests/exercise_02_fever.py::test_fever - assert 101.3 == 101.2 ± 1.0e-04
1 failed in 0.01s
```

Der erwartete Wert ist falsch: 38,5 °C sind 101,3 °F. Der Bericht zeigt `101.3 == 101.2 ± 1.0e-04`; die Toleranz von `approx` liegt bei einem Zehntausendstel, die Abweichung bei einem Zehntel. Lösung in `solution_02_fever.py`: `pytest.approx(101.3)`.

Typischer Fehler: `approx` als Rundung lesen. Es gleicht Rundungsfehler von `float` aus, keine falschen Erwartungen.

</details>

## 3. Tests auswählen

pytest sucht die Tests selbst: in Dateien `test_*.py` die Funktionen, deren Name mit `test` beginnt. Wo es sucht, steht in `pyproject.toml` im Kursordner:

```toml
[tool.pytest]
testpaths = ["tests"]
```

Dein supportbot aus Notebook 05 ist genauso aufgebaut, das Paket in `src/`, die Tests in `tests/`:

![Das uv-Projekt supportbot mit pyproject.toml, dem Paket src/supportbot mit __init__.py und answers.py und dem Ordner tests mit test_answers.py. uv run pytest durchsucht den Projektordner nach Dateien test_*.py und *_test.py, sammelt darin die Funktionen, deren Name mit test beginnt, führt sie aus und meldet das Ergebnis, zwei Punkte für zwei bestandene Tests. Die Testdatei importiert das Paket mit from supportbot.answers import answer.](../assets/12_sammeln.png)

Ohne Argumente startet `uv run pytest` alle Tests unter `testpaths`, mit einer Zeile je Datei:

```text
============================= test session starts ==============================
collected 13 items

tests/test_01_first.py ..                                                [ 15%]
tests/test_02_approx.py .                                                [ 23%]
tests/test_03_raises.py .                                                [ 30%]
tests/test_04_fixtures.py ....                                           [ 61%]
tests/test_05_parametrize.py ....                                        [ 92%]
tests/test_06_files.py .                                                 [100%]

============================== 13 passed in 0.02s ==============================
```

Die wichtigsten Aufrufe:

| Befehl | führt aus |
| --- | --- |
| `uv run pytest` | alle Tests |
| `uv run pytest tests/test_01_first.py` | die Tests einer Datei |
| `uv run pytest tests/test_01_first.py::test_boiling_point` | einen Test |
| `uv run pytest -k boiling` | die Tests, in deren Namen `boiling` vorkommt, Dateiname eingeschlossen |
| `uv run pytest -v` | alle Tests, jeden in einer eigenen Zeile |
| `uv run pytest -x` | die Tests bis zum ersten Fehlschlag |
| `uv run pytest --lf` | die Tests, die im letzten Lauf fehlschlugen |
| `uv run pytest -s` | alle Tests, mit den Ausgaben von `print` |

Mit `-v` steht vor jedem Ergebnis die Kennung des Tests, `datei::funktion`; diese Kennung kannst du pytest wieder als Argument geben. `--no-header` lässt die Kopfzeilen mit Versionen und Pfaden weg.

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

- **Testing-Ansicht:** Das Kolben-Symbol in der Aktivitätsleiste links öffnet den Test Explorer. Er zeigt die Tests als Baum, Ordner, Datei, Funktion, für `parametrize` jeden Fall einzeln. Die Pfeile oben starten alle Tests, die Pfeile neben einem Eintrag nur diesen.
- **Ein Test aus dem Editor:** Neben jeder Testfunktion steht am linken Rand ein grüner Pfeil. Ein Klick startet den Test, ein Rechtsklick bietet *Debug Test*: Der Test läuft im Debugger und hält an deinen Haltepunkten (Notebook 06).
- **Fehlschlag:** VS Code markiert die Zeile mit dem fehlgeschlagenen `assert` und öffnet darunter ein Fenster mit dem Bericht von pytest.
- **Neue Testdatei:** Eine neue Datei `test_*.py` in `tests/` erscheint nach dem Speichern im Test Explorer. `exercise_*.py` und `solution_*.py` erscheinen dort nicht, weil pytest sie nicht sammelt.

**Kurzübung 3 (3 Minuten): Einen Test auswählen.** Führe im Terminal `uv run pytest -v` aus. Führe danach `test_boiling_point` aus `test_01_first.py` allein aus, über seine Kennung. Ergebnis: `1 passed`. Starte denselben Test dann in VS Code über den grünen Pfeil im Editor.

<details>
<summary>Lösung</summary>

```powershell
uv run pytest -v --no-header tests/test_01_first.py::test_boiling_point
```

```text
============================= test session starts ==============================
collecting ... collected 1 item

tests/test_01_first.py::test_boiling_point PASSED                        [100%]

============================== 1 passed in 0.00s ===============================
```

Typischer Fehler: `uv run pytest test_boiling_point` sucht eine Datei oder einen Ordner dieses Namens und meldet `file or directory not found`. Ein Test allein braucht die Datei davor, `datei::funktion`; nach Namen filtert `-k`.

</details>

## 4. Ausnahmen prüfen

`to_fahrenheit` löst unter dem absoluten Nullpunkt einen `ValueError` aus. In JUnit prüfst du das mit `assertThrows` und einem Lambda:

```java
var error = assertThrows(IllegalArgumentException.class,
        () -> Weather.toFahrenheit(-300));
assertTrue(error.getMessage().contains("absolute zero"));
```

pytest nimmt dafür einen Kontextmanager (`with`, Notebook 06): Der Test besteht, wenn der Block darin die angegebene Ausnahme auslöst. `match` sucht einen Text in ihrer Meldung. Der Text ist ein regulärer Ausdruck; Zeichen wie `.` oder `(` haben darin eine besondere Bedeutung. `test_03_raises.py`:

```python
import pytest

from weather.temperature import to_fahrenheit


def test_below_absolute_zero():
    with pytest.raises(ValueError, match="absolute zero"):
        to_fahrenheit(-300)
```

```powershell
uv run pytest -q tests/test_03_raises.py
```

```text
.                                                                        [100%]
1 passed in 0.00s
```

Löst der Block keine Ausnahme aus, schlägt der Test mit `Failed: DID NOT RAISE` fehl. Brauchst du die Ausnahme selbst, schreib `with pytest.raises(ValueError) as error:`; nach dem Block steht sie in `error.value`.

**Kurzübung 4 (3 Minuten): Ausgabe vorhersagen.** Welche der vier Tests in `exercise_04_raises_quiz.py` bestehen? Schreib deine Vorhersage für jeden als Kommentar über den Test, dann starte die Datei. `--tb=no` lässt die Details der Fehlschläge weg.

```powershell
uv run pytest -q --tb=no tests/exercise_04_raises_quiz.py
```

<details>
<summary>Auflösung</summary>

```text
.F.F                                                                     [100%]
=========================== short test summary info ============================
FAILED tests/exercise_04_raises_quiz.py::test_b - AssertionError: Regex patte...
FAILED tests/exercise_04_raises_quiz.py::test_d - Failed: DID NOT RAISE Value...
2 failed, 2 passed in 0.01s
```

- `test_a` besteht: Typ und Text passen.
- `test_b` schlägt fehl: `match` unterscheidet Groß- und Kleinschreibung.
- `test_c` besteht: `ValueError` ist eine Unterklasse von `Exception`, wie bei `catch` in Java zählt auch die Unterklasse.
- `test_d` schlägt fehl mit `DID NOT RAISE`: -273,15 °C ist der Nullpunkt selbst, die Funktion prüft auf `<`.

Typischer Fehler: `test_c` als gute Praxis lesen. `pytest.raises(Exception)` besteht bei jedem Fehler, auch bei einem Tippfehler im Test; nimm den engsten Typ.

</details>

## 5. Fixtures

In JUnit bereitet eine Methode mit `@BeforeEach` die Testdaten vor und legt sie in einem Feld ab. In pytest heißt das Fixture: eine Funktion mit dem Dekorator `@pytest.fixture` (Notebook 10). Ein Test fordert sie an, indem er einen Parameter mit ihrem Namen hat; pytest ruft die Fixture auf und übergibt ihr Ergebnis. Aus `test_04_fixtures.py`:

```python
@pytest.fixture
def readings() -> list[float]:
    return [12.3, 18.1, 9.7, 15.0]


def test_daily_range(readings):
    assert daily_range(readings) == pytest.approx(8.4)


def test_frost_free(readings):
    assert [value for value in readings if is_frost(value)] == []
```

Beide Tests bekommen die Messwerte, ohne sie selbst anzulegen. Ein Import der Fixture ist nicht nötig: pytest findet sie über den Namen des Parameters.

**Kurzübung 5 (3 Minuten): Ausgabe vorhersagen.** In `exercise_05_fresh.py` hängt `test_add_reading` einen Wert an die Liste aus der Fixture an. Besteht danach `test_count`? Schreib deine Vorhersage als Kommentar in die Datei, dann starte sie.

```powershell
uv run pytest -q tests/exercise_05_fresh.py
```

<details>
<summary>Auflösung</summary>

```text
..                                                                       [100%]
2 passed in 0.01s
```

Ja, beide bestehen. pytest ruft die Fixture für jeden Test neu auf, jeder Test bekommt eine eigene Liste. Das entspricht JUnit, das für jede Testmethode eine neue Instanz der Testklasse anlegt und `@BeforeEach` erneut ausführt.

Typischer Fehler: Testdaten als Liste auf Modulebene ablegen statt in einer Fixture. Dann teilen sich alle Tests dieselbe Liste, und ein Test, der sie ändert, verfälscht die anderen.

</details>

Muss nach dem Test aufgeräumt werden, etwa eine Verbindung geschlossen, steht in der Fixture `yield` statt `return`. Der Code davor läuft vor dem Test, der Code danach hinterher, auch wenn der Test fehlschlägt: `@BeforeEach` und `@AfterEach` in einer Funktion. Ebenfalls aus `test_04_fixtures.py`:

```python
@pytest.fixture
def connection():
    print("open connection")
    yield "connection"
    print("close connection")


def test_query(connection):
    print("test uses", connection)
```

`-s` zeigt die Ausgaben von `print`, die pytest sonst zurückhält:

```powershell
uv run pytest -q -s tests/test_04_fixtures.py::test_query
```

```text
open connection
test uses connection
.close connection

1 passed in 0.00s
```

Die Reihenfolge: Fixture bis `yield`, dann der Test, dann der Rest der Fixture. Der Punkt für den bestandenen Test steht vor `close connection`, weil pytest das Ergebnis meldet, bevor es aufräumt.

![Oben der Code der Fixture connection mit print vor und nach yield. Darunter ihr Ablauf für einen Test: Erstens läuft der Code der Fixture bis yield und gibt den Wert heraus. Zweitens läuft der Test mit diesem Wert als Argument. Drittens läuft der Code der Fixture nach yield, auch wenn der Test fehlgeschlagen ist. Für jeden weiteren Test, der die Fixture anfordert, beginnt der Ablauf von vorn.](../assets/12_fixture.png)

### Fixtures für mehrere Testdateien (optional)

Brauchen mehrere Testdateien dieselbe Fixture, steht sie in `tests/conftest.py`. pytest lädt `conftest.py` selbst und stellt ihre Fixtures allen Tests in diesem Ordner bereit:

```python
@pytest.fixture
def stations() -> list[str]:
    return ["Berlin", "Hamburg", "Munich"]
```

`test_three_stations` in `test_04_fixtures.py` enthält weder die Fixture noch einen Import und besteht trotzdem:

```python
def test_three_stations(stations):
    assert len(stations) == 3
```

## 6. Viele Fälle mit parametrize

JUnit führt eine Testmethode mit `@ParameterizedTest` für jede Zeile einer Quelle aus, etwa `@CsvSource`. pytest macht das mit dem Dekorator `@pytest.mark.parametrize`: zuerst die Namen der Parameter in einem Text, dann eine Liste mit einem Tupel pro Fall. `test_05_parametrize.py`:

```python
import pytest

from weather.temperature import to_fahrenheit


@pytest.mark.parametrize(
    "celsius, fahrenheit",
    [(0, 32), (100, 212), (-40, -40), (37.5, 99.5)],
)
def test_to_fahrenheit(celsius, fahrenheit):
    assert to_fahrenheit(celsius) == fahrenheit
```

```powershell
uv run pytest -v --no-header tests/test_05_parametrize.py
```

```text
============================= test session starts ==============================
collecting ... collected 4 items

tests/test_05_parametrize.py::test_to_fahrenheit[0-32] PASSED            [ 25%]
tests/test_05_parametrize.py::test_to_fahrenheit[100-212] PASSED         [ 50%]
tests/test_05_parametrize.py::test_to_fahrenheit[-40--40] PASSED         [ 75%]
tests/test_05_parametrize.py::test_to_fahrenheit[37.5-99.5] PASSED       [100%]

============================== 4 passed in 0.00s ===============================
```

Aus einer Funktion werden vier Tests. In eckigen Klammern hängt pytest die Werte des Falls an den Namen. Schlägt ein Fall fehl, laufen die anderen trotzdem, und der Bericht nennt den Fall mit seinen Werten.

![Eine Testfunktion test_to_fahrenheit mit dem Dekorator parametrize und vier Fällen als Tupel: (0, 32), (100, 212), (-40, -40), (37.5, 99.5). pytest erzeugt daraus vier Tests mit den Kennungen test_to_fahrenheit[0-32], test_to_fahrenheit[100-212], test_to_fahrenheit[-40--40] und test_to_fahrenheit[37.5-99.5].](../assets/12_parametrize.png)

**Kurzübung 6 (4 Minuten): Java-Code übersetzen.** Schreib diesen JUnit-Test als pytest-Test in eine neue Datei `tests/test_frost_cases.py`. Ergebnis: `3 passed`, und im Test Explorer erscheinen drei Fälle.

```java
@ParameterizedTest
@CsvSource({"-0.5, true", "0.0, false", "4.0, false"})
void frost(double celsius, boolean expected) {
    assertEquals(expected, Weather.isFrost(celsius));
}
```

<details>
<summary>Auflösung</summary>

Lösung in `solution_06_frost_cases.py`:

```python
@pytest.mark.parametrize(
    "celsius, expected",
    [(-0.5, True), (0.0, False), (4.0, False)],
)
def test_is_frost(celsius, expected):
    assert is_frost(celsius) == expected
```

Die Fälle stehen als Tupel mit Python-Werten in der Liste, `-0.5` und `True` statt der Texte aus `@CsvSource`. Der Name der Testfunktion beginnt mit `test`, die Parameternamen im Text stimmen mit denen der Funktion überein.

Typischer Fehler: die Zeilen aus Java als Text übernehmen, `("-0.5", "true")`. JUnit wandelt die Texte in `double` und `boolean` um, pytest übergibt sie unverändert. `is_frost("-0.5")` meldet dann `TypeError: '<' not supported between instances of 'str' and 'int'`.

</details>

## 7. Dateien testen mit tmp_path

`read_readings` liest Messwerte aus einer Datei, einen Wert pro Zeile. Der Test braucht eine Datei, die danach nirgends im Weg liegt. In JUnit bekommst du dafür mit `@TempDir` ein temporäres Verzeichnis. In pytest ist es die eingebaute Fixture `tmp_path`: ein `Path` (Notebook 11) auf ein leeres Verzeichnis, für jeden Test ein eigenes. `test_06_files.py`:

```python
from weather.temperature import read_readings


def test_read_readings(tmp_path):
    path = tmp_path / "readings.txt"
    path.write_text("12.3\n18.1\n", encoding="utf-8")
    assert read_readings(path) == [12.3, 18.1]
```

```powershell
uv run pytest -q tests/test_06_files.py
```

```text
.                                                                        [100%]
1 passed in 0.01s
```

Der Test besteht, ohne eine Datei im Projekt zu hinterlassen. pytest legt die Verzeichnisse im temporären Ordner des Systems an und behält die der letzten drei Läufe; ältere löscht es selbst.

**Kurzübung 7 (3 Minuten): Einen Test schreiben.** `read_readings` überspringt leere Zeilen. Schreib dafür einen Test in eine neue Datei `tests/test_blank_lines.py`. Ergebnis: `1 passed`.

<details>
<summary>Lösung</summary>

Lösung in `solution_07_blank_lines.py`:

```python
def test_skips_blank_lines(tmp_path):
    path = tmp_path / "readings.txt"
    path.write_text("12.3\n\n18.1\n", encoding="utf-8")
    assert read_readings(path) == [12.3, 18.1]
```

Typischer Fehler: die Datei mit `Path("readings.txt")` neben den Tests anlegen. Dann bleibt sie nach dem Lauf liegen, und zwei Tests mit demselben Dateinamen überschreiben sich gegenseitig. `tmp_path` gibt jedem Test ein eigenes Verzeichnis.

</details>

## Kursprojekt: Tests für den supportbot (optional)

Schritt 12 des Kursprojekts ändert nichts am Bot, nur an seinen Tests. Im Stand `schritt_11` prüft der Test für eine fehlende Datei mit `try`, `except` und `else`, kein Test liest eine echte JSON-Datei, und jede Frage an `answer()` hat einen eigenen Test. Jetzt kommen die Werkzeuge aus diesem Teil dazu:

- `tests/conftest.py` mit den Fixtures `answers` (Beispiel-Antworten) und `answers_file` (eine `answers.json` in `tmp_path`)
- `pytest.raises` mit `match` für eine fehlende Datei und für kaputtes JSON
- `parametrize` für die Fragen an `answer()` und die Zeilen für `questions()`
- zwei Tests für `load_first()`: die Datei gewinnt, und ohne funktionierende Quelle bleibt die Liste leer

Dazu kommt `chatlog.txt` mit 16 Fragen aus einem simulierten Chat, Material für den Projektblock. Mit `schritt_12` beginnt der Projektblock an Tag 3.

**Aufgabe (20 Minuten).** Arbeite in deinem Projekt `supportbot` weiter. Hast du Schritt 11 ausgelassen, kopiere `projekt/schritt_11` wie in `projekt/README.md` beschrieben.

1. Ersetze den Test mit `try`/`except` aus Schritt 06 durch `pytest.raises`.
2. Schreib einen Test für kaputtes JSON in `tmp_path`.
3. Fasse die Fragen an `answer()` in einem parametrisierten Test zusammen; die Beispiel-Antworten liefert eine Fixture in `tests/conftest.py`.
4. Starte die Tests im Terminal im Projektordner:

```powershell
uv run pytest
```

Ergebnis: pytest meldet nur bestandene Tests, im Referenzstand `19 passed`, und im Projektordner entsteht keine neue Datei.

<details>
<summary>Lösung (Stand projekt/schritt_12), Auszug aus tests</summary>

`answers_file` in `tests/conftest.py` fordert selbst die Fixture `tmp_path` an, über einen Parameter wie ein Test:

```python
@pytest.fixture
def answers_file(tmp_path) -> Path:
    path = tmp_path / "answers.json"
    data = {"lieferung": "Konto > Bestellungen"}
    path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    return path
```

In `tests/test_answers.py`:

```python
def test_broken_json_raises_answer_file_error(tmp_path):
    path = tmp_path / "answers.json"
    path.write_text('{"passwort": "Konto",}', encoding="utf-8")
    with pytest.raises(AnswerFileError, match="kein gültiges JSON"):
        load_answers(path)
```

</details>

Die Tests des Referenzstands startest du aus dem Kursordner mit `--directory`, wie in Notebook 08. Beim ersten Lauf legt uv in `projekt/schritt_12` eine eigene `.venv` an, das dauert einen Moment:

```powershell
uv run -q --directory projekt/schritt_12 pytest --no-header
```

```text
============================= test session starts ==============================
collected 19 items

tests/test_answers.py .........                                          [ 47%]
tests/test_chat.py .....                                                 [ 73%]
tests/test_sources.py .....                                              [100%]

============================== 19 passed in 0.03s ==============================
```

19 Tests in drei Dateien, alle bestanden; deine Zahl kann abweichen. Ideen zum Weiterbauen: ein Test, der festhält, dass `Lieferadresse` nicht zum Stichwort `lieferung` passt, die Grenze der Stichwortsuche; oder ein Test für `main()` mit `capsys`, einer eingebauten Fixture, die die Ausgabe von `print` auffängt.

## Das Wichtigste in Kürze

- Ein Test ist eine Funktion `test...` in einer Datei `test_*.py`; geprüft wird mit `assert`. Klasse und Annotation braucht es nicht.
- Schlägt ein Test fehl, zeigt pytest die Werte im `assert`. Fließkommazahlen vergleichst du mit `pytest.approx`.
- Im Projekt liegt der Code in `src/`, die Tests in `tests/`; `uv run pytest` startet sie, eine Kennung `datei::funktion` oder `-k` wählt einzelne aus. In VS Code startest du sie im Test Explorer oder über den grünen Pfeil neben dem Test.
- `with pytest.raises(Typ, match=...)` prüft, ob ein Block eine Ausnahme auslöst.
- Eine Fixture ist eine Funktion mit `@pytest.fixture`; ein Test fordert sie über einen Parameter mit ihrem Namen an und bekommt frische Daten, jeder Test eigene. Code nach `yield` räumt auf.
- `@pytest.mark.parametrize` macht aus einer Testfunktion einen Test pro Fall.
- `tmp_path` gibt jedem Test ein eigenes, leeres Verzeichnis.

Zum Nachlesen: *The Quick Python Book* behandelt pytest nicht. Die Dokumentation von pytest beginnt mit „Get Started“ und erklärt in den „How-to guides“ Fixtures, `parametrize` und `tmp_path` im Detail: https://docs.pytest.org. Testen in VS Code: https://code.visualstudio.com/docs/python/testing

## Als Nächstes

Im Projektblock baust du den supportbot ab `projekt/schritt_12` aus und sicherst ihn mit eigenen Tests; die Aufgaben stehen in [projekt/projektblock.md](../projekt/projektblock.md). Danach zeigt Notebook 13 einen Ausblick auf Anwendungen aus der Praxis.
