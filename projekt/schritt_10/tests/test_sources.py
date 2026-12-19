from supportbot.answers import Answer, AnswerFileError
from supportbot.sources import DictSource, FileSource, load_first


class BrokenSource:
    def load(self) -> list[Answer]:
        raise AnswerFileError("broken")


def test_dict_source_turns_entries_into_answers():
    source = DictSource({"passwort": "Unter Konto > Sicherheit."})
    assert source.load() == [Answer("passwort", "Unter Konto > Sicherheit.")]


def test_load_first_skips_a_broken_source():
    fallback = DictSource({"rechnung": "Unter Konto > Rechnungen."})
    assert load_first([BrokenSource(), fallback]) == fallback.load()


def test_load_first_skips_a_missing_file():
    fallback = DictSource({"rechnung": "Unter Konto > Rechnungen."})
    assert load_first([FileSource("does_not_exist.txt"), fallback]) == fallback.load()
