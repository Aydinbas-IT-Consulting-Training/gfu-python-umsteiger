# Projektblock: den supportbot ausbauen

90 Minuten zu zweit. Eine Person tippt, die andere liest mit und denkt voraus; nach jeder Phase wechselt ihr. Start ist der Stand `step_12`, außer euer eigenes Projekt ist auf demselben Stand.

Kopieren und einrichten, wie in [README.md](README.md) beschrieben:

```powershell
Copy-Item -Recurse <Kursordner>\project\step_12 ~\supportbot_12
cd ~\supportbot_12
uv sync --reinstall
uv run pytest
```

Arbeitet ihr im eigenen Projekt weiter, kopiert `chatlog.txt` aus `project\step_12` in euren Projektordner.

`uv run pytest` meldet im Stand `step_12` `19 passed`. Wie ihr Tests schreibt und in VS Code startet, steht in `tests/README.md` im Kursordner (Teil 12).

Muss-Aufgaben braucht jedes Paar, Soll-Aufgaben schafft ihr meist, Kann-Aufgaben sind für schnelle Paare. Zu jeder Aufgabe gibt es Hinweise in drei Stufen; klappt die erste nicht, nehmt die nächste.

## 1. Kennenlernen (10 Minuten)

Probiert den Bot aus:

```powershell
uv run supportbot --help
uv run supportbot ask "Wo ist meine Rechnung?"
uv run supportbot chat
```

`chat` läuft, bis ihr `tschüss` eingebt.

Lest dann `main()` in `src/supportbot/__init__.py` und beantwortet zu zweit:

- Welche Funktionen laufen in welcher Reihenfolge bei `uv run supportbot ask "Rechnung"`?
- Was passiert, wenn `answers.json` fehlt?
- Warum bekommt `Kann ich die Lieferadresse ändern?` keine Antwort?

`ask` und `chat` sind Unterbefehle: `add_subparsers()` legt sie an, `args.command` enthält den Namen des gewählten (Notebook 11, Abschnitt „Unterbefehle“). `sys.stdin` ist die Eingabe im Terminal als Dateiobjekt; eine Schleife darüber liefert Zeile für Zeile.

<details>
<summary>Auflösung</summary>

- `main()` ruft `load_first()` auf, das `FileSource.load()` und darüber `load_answers()`. Danach läuft `answer()`, eingehüllt vom Dekorator `logged`, und fragt jedes `Answer`-Objekt mit `matches()`, bis eins passt.
- `load_answers()` löst `AnswerFileError` aus, `load_first()` schreibt eine Warnung ins Log und nimmt die nächste Quelle, `DictSource` mit den eingebauten Antworten. Die kennen nur `passwort` und `rechnung`.
- `matches()` sucht das Stichwort als Teiltext, und `lieferung` steht nicht in `lieferadresse`.

</details>

## 2. Ändern (25 Minuten)

**Muss: Unterbefehl `list`.** `uv run supportbot list` gibt alle Stichwörter sortiert aus, eins pro Zeile. Mit dem mitgelieferten `answers.json`:

```text
kündigen
lieferung
passwort
rechnung
```

Schreibt dazu mindestens einen Test, für eine Funktion, nicht für `main()`.

<details>
<summary>Hinweise</summary>

1. Wo legt `main()` die Unterbefehle `ask` und `chat` an, und wo entscheidet es, welcher läuft?
2. Eine Funktion `keywords(answers)` in `answers.py` gibt die sortierten Stichwörter zurück; `main()` gibt sie nur noch aus. So lässt sie sich testen.
3. `commands.add_parser("list", help="list all keywords")` und `sorted(item.keyword for item in answers)`.

</details>

**Muss: neue Antworten.** `chatlog.txt` enthält Fragen aus einem Chat. Ergänzt `answers.json` um zwei Einträge, die Fragen daraus beantworten, die bisher ohne Antwort bleiben.

<details>
<summary>Hinweise</summary>

1. Welche Fragen in `chatlog.txt` beantwortet der Bot nicht? Probiert sie mit `ask` aus.
2. Ein Stichwort passt, wenn es klein geschrieben in der Frage vorkommt. Kurze Stichwörter passen öfter, als euch lieb ist.
3. Zum Beispiel `app` und `support`.

</details>

**Soll: Zählung im Gespräch.** `chat` gibt am Ende aus, wie viele Fragen ohne Antwort blieben, etwa `1 von 2 Fragen ohne Antwort`.

<details>
<summary>Hinweise</summary>

1. Woran erkennt ihr, dass `answer()` keine Antwort gefunden hat?
2. Eine Konstante für den Text „Dazu weiß ich noch nichts.“ in `answers.py`, zwei Zähler in der Schleife von `main()`.
3. `if reply == UNKNOWN: unanswered += 1`, nach der Schleife ein f-String.

</details>

**Kann: mehrere Stichwörter pro Antwort.** `"keywords": ["passwort", "kennwort"]` in `answers.json`, `Answer.keywords` als `tuple[str, ...]`; die Tests passt ihr an.

## 3. Neu bauen (40 Minuten)

Kein Code vorgegeben, nur die Anforderung: Der Unterbefehl `stats <log>` wertet ein Chat-Protokoll aus. Jede Zeile hat das Format `YYYY-MM-DD HH:MM;Frage`, wie in `chatlog.txt`.

**Muss:** Für jedes Stichwort zählt `stats`, wie viele Fragen im Protokoll es beantwortet, häufigste zuerst; Fragen ohne Antwort zählen unter `(ohne Antwort)`. Die Logik steht in einem eigenen Modul `stats.py`, dazu mindestens ein Test mit `tmp_path` oder `parametrize`. Mit dem mitgelieferten `answers.json`, vor euren neuen Antworten:

```text
  6  (ohne Antwort)
  4  passwort
  3  rechnung
  2  lieferung
  1  kündigen
```

<details>
<summary>Hinweise</summary>

1. Drei Schritte: Fragen aus der Datei lesen, zu jeder Frage das Stichwort finden, zählen. Jeder Schritt wird eine Funktion.
2. Ein Generator `logged_questions(path)` liefert die Fragen, `find_keyword(question, answers)` das Stichwort oder `"(ohne Antwort)"`, `collections.Counter` zählt.
3. `Counter(find_keyword(q, answers) for q in questions).most_common()` und `print(f"{count:3}  {keyword}")`.

</details>

**Soll:** Die Option `--unanswered` listet danach die Fragen ohne Antwort, eine pro Zeile.

**Kann:**

- Option `--since 2026-12-17` (Typ `date.fromisoformat`): nur Fragen ab diesem Tag.
- Zählung pro Tag mit `collections.defaultdict`.
- Das Protokoll mit dem Modul `csv` (`delimiter=";"`) statt mit `split()` lesen; dazu die Dokumentation des Moduls lesen.

## 4. Besprechung (15 Minuten)

Eine mögliche Lösung liegt in `project/block_solution`. Vergleicht sie mit eurer: Was hättet ihr anders gemacht, und warum?

- Die Suche nach Teiltexten findet `lieferung` nicht in `Lieferadresse`. Wie ließe sich das verbessern?
- Wohin gehört die Suche nach dem Stichwort: in `Answer`, nach `stats.py` oder nach `answers.py`?
- Ein Generator über die Zeilen des Protokolls oder alle Zeilen auf einmal lesen: Wann ist was besser?
