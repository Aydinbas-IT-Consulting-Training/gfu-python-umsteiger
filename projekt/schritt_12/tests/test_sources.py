from supportbot.answers import Answer, AnswerFileError
from supportbot.sources import DictSource, FileSource, load_first


class BrokenSource:
    def load(self) -> list[Answer]:
        raise AnswerFileError("broken")


def test_dict_source_turns_entries_into_answers():
    source = DictSource({"passwort": "Konto > Sicherheit"})
    assert source.load() == [Answer("passwort", "Konto > Sicherheit")]


def test_load_first_takes_the_first_source_that_works(answers_file):
    fallback = DictSource({"rechnung": "Konto > Rechnungen"})
    assert load_first([FileSource(answers_file), fallback]) == [
        Answer("lieferung", "Konto > Bestellungen")
    ]


def test_load_first_skips_a_broken_source():
    fallback = DictSource({"rechnung": "Konto > Rechnungen"})
    assert load_first([BrokenSource(), fallback]) == fallback.load()


def test_load_first_skips_a_missing_file(tmp_path):
    fallback = DictSource({"rechnung": "Konto > Rechnungen"})
    missing = FileSource(tmp_path / "does_not_exist.json")
    assert load_first([missing, fallback]) == fallback.load()


def test_load_first_without_working_source_is_empty():
    assert load_first([BrokenSource()]) == []
