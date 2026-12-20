from supportbot.answers import ANSWERS, AnswerFileError, answer, load_answers


def test_keyword_is_found():
    assert answer("Wie ändere ich mein Passwort?", ANSWERS) == (
        "Dein Passwort änderst du unter Konto > Sicherheit."
    )


def test_unknown_question():
    assert answer("Wie wird das Wetter?", ANSWERS) == "Dazu weiß ich noch nichts."


def test_missing_file_raises_answer_file_error():
    try:
        load_answers("does_not_exist.txt")
    except AnswerFileError as error:
        assert "does_not_exist.txt" in str(error)
    else:
        assert False, "AnswerFileError expected"
