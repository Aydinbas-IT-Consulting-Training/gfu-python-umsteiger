# Vertiefung: Logging mit loguru (optional)

## Worum es geht

In Notebook 06 hast du `logging` aus der Standardbibliothek kennengelernt: `basicConfig()` im Hauptprogramm, `getLogger(__name__)` in jedem Modul. Für Dateien, Rotation oder JSON-Ausgabe kommen bei `logging` Handler, Formatter und Filter dazu, ähnlich wie Appender und Encoder in Logback. loguru ist ein Paket, das diese Arbeit auf einen Aufruf verkürzt und in vielen Python-Projekten das Logging übernimmt.

Diese Vertiefung ist kein Notebook: Logging-Einstellungen gelten für einen ganzen Prozess, und ein Notebook-Kernel läuft weiter, bis du ihn neu startest. Die Beispiele sind deshalb Skripte, die du einzeln startest, so wie dein Programm im Betrieb läuft. loguru ist in der Kursumgebung schon installiert (`uv sync`); in einem eigenen Projekt holst du es mit `uv add loguru`.

Alle Befehle startest du im Terminal von VS Code im Kursordner (*Terminal > New Terminal*).

1. Warum loguru
2. Ausgabeziele: Konsole, Datei, JSON
3. Meldungen mit Platzhaltern
4. Ausnahmen protokollieren
5. Kontext an Meldungen hängen
6. Anwendung und Bibliothek
7. Logs testen mit pytest
8. Logs aus `logging` übernehmen (optional)

**Lernziele**

- Du loggst mit dem fertigen `logger` von loguru und richtest Konsole, Log-Datei mit Rotation und JSON-Ausgabe im Hauptprogramm ein.
- Du protokollierst Ausnahmen mit Traceback und weißt, warum `diagnose=False` in den Betrieb gehört.
- Du hängst Kontext wie eine Anfrage-ID an Meldungen und trennst die Konfiguration einer Anwendung von einer Bibliothek.
- Du prüfst Log-Meldungen in pytest-Tests mit `caplog`.

## Was hier liegt

| Datei | Inhalt |
| --- | --- |
| `01_first_steps.py` | der fertige `logger`, Stufen |
| `02_sinks.py` | Konsole, Datei mit Rotation, JSON |
| `03_messages.py` | Platzhalter, f-Strings, Template-Strings |
| `04_exceptions.py` | `logger.exception`, `@logger.catch` |
| `05_context.py` | `bind`, `contextualize` |
| `shop/` | ein kleines Paket, das loguru als Bibliothek nutzt |
| `06_app.py` | eine Anwendung, die `shop` benutzt |
| `conftest.py`, `test_orders.py` | `caplog` mit loguru |
| `payment_client.py`, `08_intercept.py` | `logging` nach loguru umleiten |
| `exercise_*.py` | Startdateien der Kurzübungen |
| `solution_*.py` | Lösungen der Kurzübungen |
| `logs/` | entsteht beim ersten Lauf von `02_sinks.py`, nicht im Repository |

Ein einfaches `uv run pytest` im Kursordner sammelt nur `tests/` (Teil 12). Die Tests hier startest du, indem du die Datei angibst.

## 1. Warum loguru

`01_first_steps.py` ist das Lager-Beispiel aus Notebook 06, mit loguru:

```python
from loguru import logger

stock = {"Kaffee": 12, "Tee": 0}
for item, quantity in [("Kaffee", 2), ("Tee", 1)]:
    if stock[item] < quantity:
        logger.warning("Nicht lieferbar: {} x {}, {} da", quantity, item, stock[item])
        continue
    stock[item] -= quantity
    logger.info("{} x {} entnommen", quantity, item)
logger.debug("Bestand: {}", stock)
logger.trace("Diese Zeile erscheint nicht")
logger.success("Alle Bestellungen bearbeitet")
```

```powershell
uv run python logging-loguru/01_first_steps.py
```

```text
2026-12-20 21:56:42.305 +01:00 | INFO     | __main__:<module>:9 - 2 x Kaffee entnommen
2026-12-20 21:56:42.305 +01:00 | WARNING  | __main__:<module>:6 - Nicht lieferbar: 1 x Tee, 0 da
2026-12-20 21:56:42.305 +01:00 | DEBUG    | __main__:<module>:10 - Bestand: {'Kaffee': 10, 'Tee': 0}
2026-12-20 21:56:42.305 +01:00 | SUCCESS  | __main__:<module>:12 - Alle Bestellungen bearbeitet
```

Datum und Uhrzeit stehen bei dir anders; im Terminal ist die Ausgabe farbig. Kein `getLogger`, kein `basicConfig`: Es gibt genau einen `logger` für das ganze Programm, und er schreibt ab dem Import auf `stderr`, ab der Stufe `DEBUG`. Jede Zeile nennt Zeit mit Zeitzone, Stufe, Modul, Funktion und Zeile; `<module>` steht für Code außerhalb einer Funktion. Den Modulnamen musst du nicht übergeben, loguru liest ihn an der Aufrufstelle ab.

Die Stufen sind die aus Notebook 06 mit zwei zusätzlichen:

| Stufe | Zahl | wofür |
| --- | --- | --- |
| `TRACE` | 5 | noch feiner als `DEBUG`, wie `trace` in SLF4J |
| `DEBUG` | 10 | Details für die Fehlersuche |
| `INFO` | 20 | normaler Ablauf |
| `SUCCESS` | 25 | eine Aufgabe ist erfolgreich abgeschlossen |
| `WARNING` | 30 | Unerwartetes, das Programm läuft weiter |
| `ERROR` | 40 | eine Aufgabe ist fehlgeschlagen |
| `CRITICAL` | 50 | das Programm kann nicht weiterlaufen |

Eine Meldung erscheint, wenn die Zahl ihrer Stufe mindestens so groß ist wie die der eingestellten Stufe. `TRACE` liegt unter `DEBUG` und fehlt deshalb in der Ausgabe.

| Aufgabe | `logging` (Notebook 06) | loguru | SLF4J mit Logback |
| --- | --- | --- | --- |
| Logger holen | `logging.getLogger(__name__)` je Modul | `from loguru import logger` | `LoggerFactory.getLogger(...)` je Klasse |
| Ausgabe einrichten | `basicConfig()`, Handler, Formatter | `logger.add()` | `logback.xml` mit Appendern |
| Platzhalter | f-String | `{}` | `{}` |
| Warnung | `logger.warning(...)` | `logger.warning(...)` | `log.warn(...)` |

**Kurzübung 1 (3 Minuten): Java-Code übersetzen.** Übersetze den Java-Code im Kommentar von `exercise_01_translate.py` nach Python mit loguru. Ergebnis: eine `INFO`- und eine `WARNING`-Zeile.

```powershell
uv run python logging-loguru/exercise_01_translate.py
```

<details>
<summary>Lösung</summary>

Lösung in `solution_01_translate.py`:

```python
from loguru import logger

order_id, customer, total = 17, "Ada", 1250.0

logger.info("Bestellung {} für {} angelegt", order_id, customer)
if total > 1000:
    logger.warning("Große Bestellung {}: {} EUR", order_id, total)
```

```text
2026-12-20 21:56:28.330 +01:00 | INFO     | __main__:<module>:5 - Bestellung 17 für Ada angelegt
2026-12-20 21:56:28.330 +01:00 | WARNING  | __main__:<module>:7 - Große Bestellung 17: 1250.0 EUR
```

Die Zeile mit `LoggerFactory` entfällt, die Platzhalter `{}` bleiben, wie sie sind.

Typischer Fehler: `logger.warn(...)` aus SLF4J übernehmen. loguru kennt nur `warning` und meldet `AttributeError: 'Logger' object has no attribute 'warn'`.

</details>

## 2. Ausgabeziele: Konsole, Datei, JSON

Ein Ausgabeziel für Meldungen heißt bei loguru Sink, in Logback Appender. Der fertige `logger` hat einen Sink, `stderr` ab `DEBUG`. Im Hauptprogramm entfernst du ihn mit `logger.remove()` und legst mit `logger.add()` deine eigenen an. Jeder Sink hat eine eigene Stufe und ein eigenes Format. Aus `02_sinks.py`:

```python
LOG_DIR = Path(__file__).parent / "logs"

logger.remove()
logger.add(
    sys.stderr,
    level="INFO",
    format="{time:HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
)
logger.add(
    LOG_DIR / "shop.log",
    level="DEBUG",
    rotation="500 B",
    retention=3,
    compression="zip",
)
logger.add(LOG_DIR / "shop.jsonl", level="WARNING", serialize=True)
```

- **Konsole:** `sys.stderr` ab `INFO`. Im Format stehen Felder in geschweiften Klammern: `{time:HH:mm:ss}` die Uhrzeit, `{level: <8}` die Stufe links ausgerichtet auf 8 Zeichen, `{name}:{function}:{line}` Modul, Funktion und Zeile, `{message}` die Meldung.
- **Datei:** Ein `Path` oder Text als Sink schreibt in diese Datei; fehlende Ordner legt loguru an. Die Datei bekommt alles ab `DEBUG`. `rotation` beginnt eine neue Datei, sobald die alte 500 Byte erreicht, im Betrieb eher `"10 MB"` oder `"00:00"` für jeden Tag um Mitternacht. `retention=3` behält drei alte Dateien und löscht ältere, `"14 days"` behielte sie nach Alter. `compression="zip"` packt jede alte Datei. Die Datei ist in UTF-8 kodiert, auch unter Windows.
- **JSON:** `serialize=True` schreibt jede Meldung als eine Zeile JSON mit allen Feldern, für Werkzeuge, die Logs sammeln und durchsuchen.

Danach listet das Skript den Ordner `logs` und liest den letzten JSON-Eintrag mit `json` (Notebook 11). Zweiter Lauf:

```powershell
uv run python logging-loguru/02_sinks.py
```

```text
21:54:08 | INFO     | __main__:ship:30 - Bestellung 1 versendet
21:54:08 | INFO     | __main__:ship:30 - Bestellung 2 versendet
21:54:08 | WARNING  | __main__:ship:28 - Bestellung 3 wartet auf Ware
21:54:08 | INFO     | __main__:ship:30 - Bestellung 4 versendet
21:54:08 | INFO     | __main__:ship:30 - Bestellung 5 versendet
21:54:08 | WARNING  | __main__:ship:28 - Bestellung 6 wartet auf Ware
Dateien in logs:
  shop.2026-12-20_21-54-08_666208.log.zip
  shop.2026-12-20_21-54-08_668494.log.zip
  shop.2026-12-20_21-54-08_753554.log.zip
  shop.jsonl
  shop.log
Letzter JSON-Eintrag: WARNING Bestellung 6 wartet auf Ware
```

Auf der Konsole fehlen die `DEBUG`-Zeilen, in `shop.log` stehen sie. Alte Dateien tragen Datum und Uhrzeit der Rotation im Namen, bei dir andere; nach dem ersten Lauf sind es zwei, ab dem zweiten bleiben es drei. Öffne `logging-loguru/logs/shop.log` und `shop.jsonl` in VS Code und vergleiche.

> ⚠️ **Achtung:** Ohne `logger.remove()` bleibt der Standard-Sink bestehen, und jede Meldung ab `DEBUG` erscheint auf der Konsole zusätzlich zu deinem eigenen Sink.

**Kurzübung 2 (3 Minuten): Ausgabe vorhersagen.** Welche Zeilen schreibt `exercise_02_levels.py`, und wie oft? Schreib deine Vorhersage als Kommentar in die Datei, dann starte sie.

```powershell
uv run python logging-loguru/exercise_02_levels.py
```

<details>
<summary>Auflösung</summary>

```text
SUCCESS: Bestellung 17 bezahlt
WARNING: Lager knapp
ERROR: Versand fehlgeschlagen
ERROR: Versand fehlgeschlagen
```

`SUCCESS` liegt mit 25 zwischen `INFO` und `WARNING`; `DEBUG` und `INFO` fallen weg. Das zweite `add()` ersetzt den ersten Sink nicht, es kommt dazu: Die `ERROR`-Meldung geht an beide Sinks und erscheint zweimal.

Typischer Fehler: `add()` als Einstellung lesen, die eine frühere überschreibt. Jedes `add()` ist ein weiterer Sink; um einen Sink zu ändern, entfernst du ihn mit `remove()` und legst ihn mit `add()` neu an.

</details>

## 3. Meldungen mit Platzhaltern

loguru setzt Argumente in die `{}` der Meldung ein, wie `str.format()` und wie SLF4J. Aus `03_messages.py`:

```python
order_id, customer = 17, "Ada"
logger.info("Bestellung {} für {} angelegt", order_id, customer)
logger.info("Bestellung {order} angelegt", order=order_id)
logger.info(t"Bestellung {order_id} für {customer} angelegt")

payload = {"id": order_id}
logger.info(f"Empfangen: {payload}")
try:
    logger.info(f"Empfangen: {payload}", source="api")
except ValueError as error:
    print("ValueError:", str(error).splitlines()[0])
```

```powershell
uv run python logging-loguru/03_messages.py
```

```text
INFO     | Bestellung 17 für Ada angelegt
INFO     | Bestellung 17 angelegt
INFO     | Bestellung 17 für Ada angelegt
INFO     | Empfangen: {'id': 17}
ValueError: The logging message could not be formatted with the provided arguments.
```

- Mit Platzhaltern setzt loguru den Text erst zusammen, wenn ein Sink die Meldung annimmt. Benannte Argumente wie `order=` landen zusätzlich als Kontext im Feld `extra` (Abschnitt 5).
- Ein Template-String `t"..."` sieht aus wie ein f-String, liefert aber Text und Werte getrennt; loguru setzt ihn ebenfalls erst bei Bedarf zusammen.
- Ein f-String ist schon fertiger Text. Das geht gut, solange der Aufruf keine weiteren Argumente hat. Mit Argumenten formatiert loguru den fertigen Text ein zweites Mal, und die geschweiften Klammern aus dem `dict` gelten als Platzhalter: `ValueError`. Nimm deshalb Platzhalter oder einen Template-String.

Die Argumente selbst berechnet Python vor dem Aufruf, wie bei jeder Funktion. Ist ein Wert teuer, übergibst du mit `logger.opt(lazy=True)` eine Funktion; loguru ruft sie nur auf, wenn die Meldung erscheint.

**Kurzübung 3 (4 Minuten): Ausgabe vorhersagen.** Der Sink in `exercise_03_lazy.py` nimmt Meldungen ab `INFO` an, beide Aufrufe loggen mit `DEBUG`. Wie oft erscheint `Bericht wird berechnet`? Starte die Datei. Ändere sie dann so, dass `stock_report` bei einer `DEBUG`-Meldung nicht aufgerufen wird.

```powershell
uv run python logging-loguru/exercise_03_lazy.py
```

<details>
<summary>Auflösung</summary>

```text
Bericht wird berechnet
Bericht wird berechnet
```

Zweimal, obwohl keine Meldung erscheint: Python ruft `stock_report()` auf, bevor `logger.debug` entscheidet, ob die Stufe reicht. Das gilt für Platzhalter wie für f-Strings. Lösung in `solution_03_lazy.py`:

```python
logger.opt(lazy=True).debug("Bestand: {}", stock_report)
logger.opt(lazy=True).info("Bestand: {}", stock_report)
```

```text
Bericht wird berechnet
INFO: Bestand: Kaffee: 10, Tee: 0
```

Übergeben wird `stock_report` ohne Klammern, die Funktion selbst (Notebook 04). Die `DEBUG`-Meldung ruft sie nicht auf, die `INFO`-Meldung schon.

Typischer Fehler: `opt(lazy=True)` mit `stock_report()`. Dann rechnet Python wieder vorher, und sobald die Meldung erscheint, versucht loguru, den fertigen Text aufzurufen: `TypeError: 'str' object is not callable`.

</details>

## 4. Ausnahmen protokollieren

`logger.exception(...)` im `except`-Block schreibt die Meldung als `ERROR` mit Traceback, wie in Notebook 06. Der Dekorator `@logger.catch` (Notebook 10) fängt jede Ausnahme einer Funktion ab und protokolliert sie; das Programm läuft danach weiter. Aus `04_exceptions.py`:

```python
logger.remove()
logger.add(sys.stderr, format="{level: <8} | {message}", diagnose=True)


def average_price(total: float, count: int) -> float:
    return total / count


try:
    average_price(30.0, 0)
except ZeroDivisionError:
    logger.exception("Durchschnitt nicht berechenbar")


@logger.catch
def report(prices: list[float]) -> None:
    average = average_price(sum(prices), len(prices))
    logger.info("Durchschnitt: {}", average)


report([])
logger.info("Das Programm läuft weiter")
```

```powershell
uv run python logging-loguru/04_exceptions.py
```

Gekürzt auf den Teil von `logger.exception`, Pfade verkürzt:

```text
ERROR    | Durchschnitt nicht berechenbar
Traceback (most recent call last):

> File "logging-loguru/04_exceptions.py", line 14, in <module>
    average_price(30.0, 0)
    └ <function average_price at 0x...>

  File "logging-loguru/04_exceptions.py", line 10, in average_price
    return total / count
           │       └ 0
           └ 30.0

ZeroDivisionError: division by zero
```

Danach folgt der Traceback aus `report` mit der Kopfzeile `An error has been caught in function '<module>', ...` und zum Schluss `INFO     | Das Programm läuft weiter`.

Zwei Einstellungen von `add()` bestimmen, wie viel der Traceback zeigt:

- `diagnose=True` schreibt unter jede Zeile die Werte der Variablen, hier `total` und `count`. Bei der Fehlersuche spart das den Debugger. Im Betrieb gehört `diagnose=False` hinein: Die Werte landen sonst in der Log-Datei, auch Passwörter, Tokens oder Kundendaten. Ohne Angabe ist `diagnose` eingeschaltet.
- `backtrace=True`, ebenfalls eingeschaltet, zeigt auch die Aufrufe oberhalb der Stelle, an der die Ausnahme gefangen wurde; `>` markiert diese Stelle.

`@logger.catch` gehört an den Rand des Programms, etwa um `main()`, damit eine unerwartete Ausnahme im Log landet statt nur auf der Konsole. Mitten im Code verschluckt es Fehler wie `except Exception`.

**Kurzübung 4 (3 Minuten): Traceback lesen.** Starte `exercise_04_secret.py` und finde die Zeile, die den Token zeigt. Ändere dann `logger.add(...)` so, dass der Traceback bleibt, der Token aber verschwindet.

```powershell
uv run python logging-loguru/exercise_04_secret.py
```

<details>
<summary>Auflösung</summary>

Ausgabe, Pfade verkürzt:

```text
ERROR | Anmeldung fehlgeschlagen
Traceback (most recent call last):

> File "logging-loguru/exercise_04_secret.py", line 16, in <module>
    connect("shop", token)
    │               └ 'geheim-4711'
    └ <function connect at 0x...>

  File "logging-loguru/exercise_04_secret.py", line 11, in connect
    raise ValueError(f"Token für {user} hat das falsche Format")
                                  └ 'shop'

ValueError: Token für shop hat das falsche Format
```

Die Fehlermeldung nennt den Token nicht, die Werte von `diagnose` schon. Lösung in `solution_04_secret.py`:

```python
logger.add(sys.stderr, format="{level} | {message}", diagnose=False)
```

```text
ERROR | Anmeldung fehlgeschlagen
Traceback (most recent call last):
> File "logging-loguru/solution_04_secret.py", line 16, in <module>
    connect("shop", token)
  File "logging-loguru/solution_04_secret.py", line 11, in connect
    raise ValueError(f"Token für {user} hat das falsche Format")
ValueError: Token für shop hat das falsche Format
```

Statt im Code kannst du `diagnose` im Betrieb über die Umgebungsvariable `LOGURU_DIAGNOSE=NO` abschalten; ein `diagnose=` in `add()` hat Vorrang.

Typischer Fehler: den Token aus der Fehlermeldung heraushalten und `diagnose` vergessen. Geheimnisse stehen in Variablen, und `diagnose` zeigt Variablen.

</details>

## 5. Kontext an Meldungen hängen

In Java hängst du mit dem MDC von SLF4J eine Anfrage-ID an alle Meldungen eines Threads und entfernst sie danach wieder. loguru kennt dafür zwei Wege, beide schreiben ins Feld `extra` der Meldung:

- `logger.bind(component="payment")` gibt einen neuen Logger zurück, der den Kontext an jede seiner Meldungen hängt. Der globale `logger` bleibt unverändert.
- `with logger.contextualize(request_id=...):` hängt den Kontext an alle Meldungen im Block, auch an die aus aufgerufenen Funktionen, und entfernt ihn am Ende des Blocks, wie `MDC.put` und `MDC.remove` in `try`/`finally`.

Aus `05_context.py`:

```python
logger.remove()
logger.add(sys.stderr, format="{level: <8} | {extra} | {message}")


def check_stock(item: str) -> None:
    logger.info("Prüfe Lager für {}", item)


def handle_request(request_id: str, items: list[str]) -> None:
    with logger.contextualize(request_id=request_id):
        logger.info("Anfrage beginnt")
        for item in items:
            check_stock(item)


payment_logger = logger.bind(component="payment")
payment_logger.info("Zahlung geprüft")
handle_request("r-101", ["Kaffee", "Tee"])
logger.info("Ohne Kontext")
```

```powershell
uv run python logging-loguru/05_context.py
```

```text
INFO     | {'component': 'payment'} | Zahlung geprüft
INFO     | {'request_id': 'r-101'} | Anfrage beginnt
INFO     | {'request_id': 'r-101'} | Prüfe Lager für Kaffee
INFO     | {'request_id': 'r-101'} | Prüfe Lager für Tee
INFO     | {} | Ohne Kontext
```

`check_stock` kennt die Anfrage-ID nicht und loggt sie trotzdem mit. `{extra}` zeigt das ganze `dict`; einen einzelnen Wert holt `{extra[request_id]}` ins Format. In einem JSON-Sink steht `extra` als eigenes Feld, gut zum Filtern nach einer Anfrage.

**Kurzübung 5 (3 Minuten): Fehlermeldung lesen.** Starte `exercise_05_extra.py`. Eine der beiden Meldungen fehlt, an ihrer Stelle steht ein `--- Logging error in Loguru Handler #1 ---`. Lies die Fehlermeldung darin und sorge dafür, dass die fehlende Meldung mit `-` als Bestellnummer erscheint.

```powershell
uv run python logging-loguru/exercise_05_extra.py
```

<details>
<summary>Auflösung</summary>

Gekürzt:

```text
--- Logging error in Loguru Handler #1 ---
Record was: {..., 'extra': {}, ..., 'message': 'Shop startet', ...}
...
ValueError: Failed to format log record: key 'order_id' not found.
...
--- End of logging error ---
INFO | 17 | Bestellung angelegt
```

`Shop startet` wird vor dem `with`-Block geloggt, `extra` ist leer, und das Format verlangt `extra[order_id]`. loguru bricht das Programm nicht ab, sondern meldet den Fehler des Sinks und macht weiter. Lösung in `solution_05_extra.py`: Ein Standardwert für `extra`, direkt nach `add()`:

```python
logger.configure(extra={"order_id": "-"})
```

```text
INFO | - | Shop startet
INFO | 17 | Bestellung angelegt
```

`contextualize` überdeckt den Standardwert im Block.

Typischer Fehler: `{extra[...]}` ins Format schreiben und nur die Meldungen mit Kontext prüfen. Der Fehler zeigt sich erst bei der ersten Meldung ohne Kontext, oft beim Programmstart.

</details>

## 6. Anwendung und Bibliothek

loguru hat einen einzigen `logger` für den ganzen Prozess. Daraus folgt eine Regel, die die Dokumentation von loguru ausdrücklich nennt:

- **Anwendung:** Sinks richtest du an einer Stelle ein, im Einstiegspunkt, in `main()` oder unter `if __name__ == "__main__":`. Alle anderen Module importieren nur `logger` und loggen.
- **Bibliothek:** Ein Paket, das andere importieren, ruft nie `add()` auf; seine Sinks bekämen sonst auch die Meldungen der Anwendung. Es schaltet seine Meldungen in `__init__.py` mit `logger.disable("paket")` ab. Die Anwendung schaltet sie bei Bedarf mit `logger.enable("paket")` ein.

Das entspricht SLF4J: Eine Bibliothek hängt nur von der API ab, erst die Anwendung bringt Logback und `logback.xml` mit.

Das Paket `shop` spielt die Bibliothek. `shop/__init__.py`:

```python
from loguru import logger

logger.disable("shop")
```

`shop/orders.py` loggt, ohne etwas einzurichten:

```python
from loguru import logger


def place_order(item: str, quantity: int, stock: dict[str, int]) -> bool:
    available = stock.get(item, 0)
    if quantity > available:
        logger.warning("Nicht lieferbar: {} x {}, {} da", quantity, item, available)
        return False
    stock[item] = available - quantity
    logger.info("{} x {} bestellt", quantity, item)
    return True
```

Die Anwendung `06_app.py` richtet alles in `main()` ein:

```python
def main() -> None:
    logger.remove()
    logger.add(sys.stderr, level="INFO", format="{level: <8} | {name} | {message}")
    logger.enable("shop")

    stock = {"Kaffee": 12, "Tee": 0}
    place_order("Kaffee", 2, stock)
    place_order("Tee", 1, stock)
    logger.info("Restbestand: {}", stock)


if __name__ == "__main__":
    main()
```

```powershell
uv run python logging-loguru/06_app.py
```

```text
INFO     | shop.orders | 2 x Kaffee bestellt
WARNING  | shop.orders | Nicht lieferbar: 1 x Tee, 0 da
INFO     | __main__ | Restbestand: {'Kaffee': 10, 'Tee': 0}
```

`{name}` zeigt das Modul, aus dem eine Meldung stammt. `disable` und `enable` wirken auf einen Modulnamen und alle darunter, `"shop"` also auch auf `shop.orders`. Python findet `shop`, weil es den Ordner des gestarteten Skripts durchsucht (Notebook 05).

**Kurzübung 6 (3 Minuten): Fehler finden.** `exercise_06_app.py` zeigt nur die eigene Zeile `Restbestand`, die Meldungen aus `shop` fehlen. Finde den Fehler.

```powershell
uv run python logging-loguru/exercise_06_app.py
```

<details>
<summary>Auflösung</summary>

```text
INFO     | __main__ | Restbestand: {'Kaffee': 10, 'Tee': 0}
```

Die Anwendung schaltet `"orders"` ein, die Meldungen tragen aber den Namen `shop.orders`, und abgeschaltet hat die Bibliothek `"shop"`. Lösung in `solution_06_app.py`: `logger.enable("shop")`. Dann erscheinen alle drei Zeilen wie bei `06_app.py`.

Typischer Fehler: In der Bibliothek `logger.add()` aufrufen, damit „man etwas sieht“. Dann schreibt jede Meldung der Anwendung zusätzlich in diesen Sink, und die Anwendung kann es nur mit `logger.remove()` rückgängig machen, das auch ihre eigenen Sinks entfernt.

</details>

## 7. Logs testen mit pytest

pytest hat für Logs die eingebaute Fixture `caplog` (Teil 12, Fixtures). Sie hängt sich an `logging` aus der Standardbibliothek; Meldungen von loguru sieht sie nicht. Ein Test, der eine Warnung prüft, findet in `caplog.text` dann nur `''`.

Die Dokumentation von loguru („Migrating from logging to loguru“, „Replacing caplog fixture from pytest library“) gibt dafür eine Fixture an. Sie hängt die Handler, die pytest für `caplog` und die Ausgabe im Bericht benutzt, als Sinks an loguru. Mit `autouse=True` läuft sie für jeden Test im Ordner, ohne dass ein Test sie anfordert. `conftest.py`:

```python
@pytest.fixture(autouse=True)
def propagate_logs(request):
    """Sends loguru messages to the handlers of pytest, so caplog sees them."""
    plugin = request.config.pluginmanager.getplugin("logging-plugin")
    logger.remove()
    handler_ids = [
        logger.add(handler, format="{message}", level=0)
        for handler in [
            plugin.caplog_handler,
            plugin.log_cli_handler,
            plugin.report_handler,
        ]
    ]
    yield
    for handler_id in handler_ids:
        logger.remove(handler_id)


@pytest.fixture(autouse=True)
def shop_logging():
    """Turns on the log messages of the shop package for each test."""
    logger.enable("shop")
    yield
    logger.disable("shop")
```

Die zweite Fixture schaltet die Meldungen von `shop` ein; sonst blieben sie abgeschaltet (Abschnitt 6), und `caplog` bliebe trotz der ersten Fixture leer. `test_orders.py`:

```python
from shop.orders import place_order


def test_out_of_stock_logs_warning(caplog):
    assert not place_order("Tee", 1, {"Tee": 0})
    assert "Nicht lieferbar: 1 x Tee, 0 da" in caplog.text
```

```powershell
uv run pytest -q logging-loguru/test_orders.py
```

```text
.                                                                        [100%]
1 passed in 0.01s
```

`caplog.text` ist die Ausgabe als Text, `caplog.records` die Liste der einzelnen Meldungen mit Feldern wie `levelname` und `message`.

**Kurzübung 7 (4 Minuten): Einen Test schreiben.** Schreib in eine neue Datei `logging-loguru/test_order_placed.py` einen Test: Eine erfolgreiche Bestellung von 2 x Kaffee bei 12 im Lager erzeugt genau eine Meldung, mit der Stufe `INFO` und dem Text `2 x Kaffee bestellt`. Ergebnis: `1 passed`.

```powershell
uv run pytest -q logging-loguru/test_order_placed.py
```

<details>
<summary>Lösung</summary>

Lösung in `solution_07_order_placed.py`:

```python
def test_order_logs_info(caplog):
    stock = {"Kaffee": 12}
    assert place_order("Kaffee", 2, stock)
    assert stock == {"Kaffee": 10}
    assert [record.levelname for record in caplog.records] == ["INFO"]
    assert caplog.records[0].message == "2 x Kaffee bestellt"
```

Die Liste der Stufen prüft beides auf einmal: genau eine Meldung, und sie hat die Stufe `INFO`.

Typischer Fehler: `"INFO" in caplog.text` prüfen. `caplog.text` enthält bei jeder Meldung Stufe, Modul und Zeile, `INFO     shop.orders:orders.py:10 2 x Kaffee bestellt`; der Test bestünde auch, wenn eine zweite, unerwartete Meldung dazukäme.

</details>

## 8. Logs aus `logging` übernehmen (optional)

Viele Bibliotheken loggen mit `logging` aus der Standardbibliothek. Damit ihre Meldungen in deinen loguru-Sinks landen, mit demselben Format und in derselben Datei, hängst du einen Handler an `logging`, der jede Meldung an loguru weiterreicht. Die Dokumentation von loguru gibt ihn als `InterceptHandler` an; `08_intercept.py` übernimmt ihn. Er übersetzt die Stufe und sucht im Aufrufstapel die Stelle, an der die Bibliothek geloggt hat, damit `{name}` und `{function}` stimmen.

`payment_client.py` spielt die Bibliothek und loggt mit `logging.getLogger(__name__)`. Die Anwendung richtet in `main()` zuerst loguru ein und leitet dann `logging` um; `force=True` ersetzt Handler, die schon eingerichtet waren, `level=0` lässt alle Stufen durch, gefiltert wird in den Sinks von loguru:

```python
def main() -> None:
    logger.remove()
    logger.add(sys.stderr, format="{level: <8} | {name}:{function} | {message}")
    logging.basicConfig(handlers=[InterceptHandler()], level=0, force=True)

    logger.info("Zahlung startet")
    charge(1250.0)
```

```powershell
uv run python logging-loguru/08_intercept.py
```

```text
INFO     | __main__:main | Zahlung startet
INFO     | payment_client:charge | Belaste 1250.00 EUR
WARNING  | payment_client:charge | Betrag über dem Limit
```

Die beiden letzten Zeilen stammen aus `logging`, stehen aber im Format von loguru.

## Kursprojekt: supportbot mit loguru (optional)

Kein neuer Projektschritt, eine Idee zum Weiterbauen ab `project/step_12`: Stell den supportbot von `logging` auf loguru um.

- `uv add loguru` im Projektordner.
- In `answers.py` und `sources.py` statt `logger = logging.getLogger(__name__)` nur `from loguru import logger`; f-Strings in Log-Aufrufen werden zu Platzhaltern.
- In `main()` statt `basicConfig()`: `logger.remove()` und `logger.add(sys.stderr, level="DEBUG" if args.debug else "INFO")`, dazu eine Log-Datei mit `rotation`, `retention` und `diagnose=False`.
- Ein Test mit `caplog`, der die Warnung bei fehlender `answers.json` prüft, mit der Fixture aus Abschnitt 7 in `tests/conftest.py`.

## Das Wichtigste in Kürze

- loguru bringt einen fertigen `logger` mit: `from loguru import logger`, kein `getLogger`, keine Handler. Stufen wie in `logging`, dazu `TRACE` und `SUCCESS`.
- Sinks richtest du im Hauptprogramm ein: `logger.remove()`, dann ein `logger.add()` je Ziel, mit eigener Stufe und eigenem Format. Für Dateien `rotation`, `retention` und `compression`, für JSON `serialize=True`.
- Meldungen mit Platzhaltern `{}` oder Template-Strings, f-Strings nur ohne weitere Argumente. Teure Werte mit `opt(lazy=True)`.
- `logger.exception(...)` im `except`-Block, `@logger.catch` am Rand des Programms. Im Betrieb `diagnose=False`, sonst stehen Variablenwerte und Geheimnisse im Log.
- `bind()` und `contextualize()` hängen Kontext ins Feld `extra`, im Format `{extra[name]}`.
- Eine Anwendung richtet Sinks im Einstiegspunkt ein; eine Bibliothek ruft nur `logger.disable("paket")` auf, die Anwendung `logger.enable("paket")`.
- `caplog` sieht loguru erst mit der Fixture aus der Dokumentation in `conftest.py`.

Zum Nachlesen: Die Dokumentation von loguru, https://loguru.readthedocs.io/en/stable/, mit dem Überblick „Take the tour“ (dort auch der `InterceptHandler`), der Referenz zu `logger.add()` und den Abschnitten „Code Snippets and Recipes“ (Bibliothek und Anwendung, Sicherheit) und „Migrating from logging to loguru“ (`caplog`).
