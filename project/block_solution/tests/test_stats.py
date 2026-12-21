import pytest

from supportbot.answers import keywords
from supportbot.stats import UNANSWERED, count_keywords, find_keyword, logged_questions


def test_keywords_are_sorted(answers):
    assert keywords(list(reversed(answers))) == ["passwort", "rechnung"]


@pytest.mark.parametrize(
    "question, expected",
    [
        ("Passwort vergessen", "passwort"),
        ("Rechnung als PDF", "rechnung"),
        ("Gibt es einen Newsletter?", UNANSWERED),
    ],
)
def test_find_keyword(answers, question, expected):
    assert find_keyword(question, answers) == expected


def test_count_keywords(answers):
    questions = ["Passwort vergessen", "Passwort ändern", "Habt ihr eine App?"]
    assert count_keywords(questions, answers) == {"passwort": 2, UNANSWERED: 1}


def test_logged_questions_drops_the_time(tmp_path):
    log = tmp_path / "chatlog.txt"
    log.write_text(
        "2026-12-15 08:58;Passwort vergessen\n2026-12-15 09:12;Rechnung als PDF\n",
        encoding="utf-8",
    )
    assert list(logged_questions(log)) == ["Passwort vergessen", "Rechnung als PDF"]


def test_logged_questions_keeps_a_semicolon_in_the_question(tmp_path):
    log = tmp_path / "chatlog.txt"
    log.write_text("2026-12-15 08:58;Passwort weg; was nun?\n", encoding="utf-8")
    assert list(logged_questions(log)) == ["Passwort weg; was nun?"]
