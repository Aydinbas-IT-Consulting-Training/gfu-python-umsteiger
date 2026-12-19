from supportbot.chat import questions


def test_questions_are_stripped_and_empty_lines_skipped():
    lines = ["  Passwort vergessen\n", "\n", "Rechnung fehlt\n"]
    assert list(questions(lines)) == ["Passwort vergessen", "Rechnung fehlt"]


def test_goodbye_ends_the_chat_and_leaves_the_rest_unread():
    lines = iter(["Passwort vergessen\n", "Tschüss\n", "noch eine Frage\n"])
    assert list(questions(lines)) == ["Passwort vergessen"]
    assert next(lines) == "noch eine Frage\n"
