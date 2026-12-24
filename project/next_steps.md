# Den supportbot weiterbauen (freiwillig)

Aufgaben für alle, die im Kurs schneller fertig sind oder danach weitermachen wollen. Die letzte, `stats`, gibt nur die Anforderung vor: Aufbau, Funktionen und Tests entwirfst du selbst.

Du brauchst den Stand nach Teil 12: dein eigenes Projekt oder eine Kopie von `project/step_12`, eingerichtet wie in [README.md](README.md) beschrieben. Kopiere in dein eigenes Projekt noch `chatlog.txt` aus `project/step_12`, ein Protokoll mit 16 Fragen aus einem simulierten Chat.

Zu den größeren Aufgaben gibt es Hinweise in drei Stufen; klappt es mit der ersten nicht, nimm die nächste. Eine mögliche Lösung liegt in `project/next_steps_solution`.

## 1. Unterbefehl `list`

`uv run supportbot list` gibt alle Stichwörter sortiert aus, eins pro Zeile. Mit dem mitgelieferten `answers.json`:

```text
kündigen
lieferung
passwort
rechnung
```

Schreib dazu mindestens einen Test, für eine Funktion, nicht für `main()`.

<details>
<summary>Hinweise</summary>

1. Wo legt `main()` die Unterbefehle `ask` und `chat` an, und wo entscheidet es, welcher läuft?
2. Eine Funktion `keywords(answers)` in `answers.py` gibt die sortierten Stichwörter zurück; `main()` gibt sie nur noch aus. So lässt sie sich testen.
3. `commands.add_parser("list", help="list all keywords")` und `sorted(item.keyword for item in answers)`.

</details>

## 2. Neue Antworten

Ergänze `answers.json` um zwei Einträge, die Fragen aus `chatlog.txt` beantworten, die bisher ohne Antwort bleiben.

<details>
<summary>Hinweise</summary>

1. Welche Fragen in `chatlog.txt` beantwortet der Bot nicht? Probier sie mit `ask` aus.
2. Ein Stichwort passt, wenn es klein geschrieben in der Frage vorkommt. Kurze Stichwörter passen öfter, als dir lieb ist.
3. Zum Beispiel `app` und `support`.

</details>

## 3. Zählung im Gespräch

`chat` gibt am Ende aus, wie viele Fragen ohne Antwort blieben, etwa `1 von 2 Fragen ohne Antwort`.

<details>
<summary>Hinweise</summary>

1. Woran erkennst du, dass `answer()` keine Antwort gefunden hat?
2. Eine Konstante für den Text „Dazu weiß ich noch nichts.“ in `answers.py`, zwei Zähler in der Schleife von `main()`.
3. `if reply == UNKNOWN: unanswered += 1`, nach der Schleife ein f-String.

</details>

## 4. Unterbefehl `stats`

`stats <log>` wertet ein Chat-Protokoll aus. Jede Zeile hat das Format `YYYY-MM-DD HH:MM;Frage`, wie in `chatlog.txt`. Für jedes Stichwort zählt `stats`, wie viele Fragen im Protokoll es beantwortet, häufigste zuerst; Fragen ohne Antwort zählen unter `(ohne Antwort)`. Die Logik steht in einem eigenen Modul `stats.py`, dazu mindestens ein Test mit `tmp_path` oder `parametrize`. Mit dem mitgelieferten `answers.json`, ohne die neuen Antworten aus Aufgabe 2:

```text
  6  (ohne Antwort)
  4  passwort
  3  rechnung
  2  lieferung
  1  kündigen
```

Die Option `--unanswered` listet danach die Fragen ohne Antwort, eine pro Zeile.

<details>
<summary>Hinweise</summary>

1. Drei Schritte: Fragen aus der Datei lesen, zu jeder Frage das Stichwort finden, zählen. Jeder Schritt wird eine Funktion.
2. Ein Generator `logged_questions(path)` (Notebook 10, optional) oder eine Funktion, die eine Liste zurückgibt, liefert die Fragen, `find_keyword(question, answers)` das Stichwort oder `"(ohne Antwort)"`, `collections.Counter` zählt (Notebook 11, Abschnitt 5).
3. `Counter(find_keyword(q, answers) for q in questions).most_common()` und `print(f"{count:3}  {keyword}")`.

</details>

## Weitere Ideen

- Mehrere Stichwörter pro Antwort: `"keywords": ["passwort", "kennwort"]` in `answers.json`, `Answer.keywords` als `tuple[str, ...]`; die Tests passt du an.
- `stats` mit der Option `--since 2026-12-17` (Typ `date.fromisoformat`): nur Fragen ab diesem Tag.
- Die Fragen pro Tag zählen, mit `collections.defaultdict` (Notebook 11, Abschnitt 5).
- `Kann ich die Lieferadresse ändern?` bekommt keine Antwort: `matches()` sucht das Stichwort als Teiltext, und `lieferung` steht nicht in `lieferadresse`. Wie ließe sich die Suche verbessern?
