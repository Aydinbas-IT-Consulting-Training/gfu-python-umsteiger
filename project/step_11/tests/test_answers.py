from pathlib import Path

from supportbot.answers import Answer, AnswerFileError, answer, load_answers

SAMPLE = [
    Answer("passwort", "Dein Passwort änderst du unter Konto > Sicherheit."),
    Answer("rechnung", "Deine Rechnungen findest du unter Konto > Rechnungen."),
]


def test_keyword_is_found():
    assert answer("Wie ändere ich mein Passwort?", SAMPLE) == (
        "Dein Passwort änderst du unter Konto > Sicherheit."
    )


def test_unknown_question():
    assert answer("Wie wird das Wetter?", SAMPLE) == "Dazu weiß ich noch nichts."


def test_matches_ignores_case():
    assert Answer("passwort", "...").matches("PASSWORT vergessen")


def test_equal_answers_are_one_set_element():
    assert {Answer("passwort", "a"), Answer("passwort", "a")} == {
        Answer("passwort", "a")
    }


def test_missing_file_raises_answer_file_error():
    try:
        load_answers(Path("does_not_exist.json"))
    except AnswerFileError as error:
        assert "does_not_exist.json" in str(error)
    else:
        assert False, "AnswerFileError expected"
