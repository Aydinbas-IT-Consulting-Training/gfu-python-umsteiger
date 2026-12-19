import pytest

from supportbot.answers import Answer, AnswerFileError, answer, load_answers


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


def test_equal_answers_are_one_set_element():
    assert {Answer("passwort", "a"), Answer("passwort", "a")} == {
        Answer("passwort", "a")
    }


def test_load_answers_reads_json(answers_file):
    assert load_answers(answers_file) == [Answer("lieferung", "Konto > Bestellungen")]


def test_missing_file_raises_answer_file_error(tmp_path):
    with pytest.raises(AnswerFileError, match="fehlt"):
        load_answers(tmp_path / "does_not_exist.json")


def test_broken_json_raises_answer_file_error(tmp_path):
    path = tmp_path / "answers.json"
    path.write_text('{"passwort": "Konto",}', encoding="utf-8")
    with pytest.raises(AnswerFileError, match="kein gültiges JSON"):
        load_answers(path)
