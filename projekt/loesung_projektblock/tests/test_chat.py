import pytest

from supportbot.chat import questions


@pytest.mark.parametrize(
    "lines, expected",
    [
        (["  Passwort vergessen\n"], ["Passwort vergessen"]),
        (["\n", "Rechnung fehlt\n", "   \n"], ["Rechnung fehlt"]),
        (["Passwort\n", "Tschüss\n", "Rechnung\n"], ["Passwort"]),
        ([], []),
    ],
)
def test_questions(lines, expected):
    assert list(questions(lines)) == expected


def test_goodbye_leaves_the_rest_unread():
    lines = iter(["Passwort vergessen\n", "tschüss\n", "noch eine Frage\n"])
    list(questions(lines))
    assert next(lines) == "noch eine Frage\n"
