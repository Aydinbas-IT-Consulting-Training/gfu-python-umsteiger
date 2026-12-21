from collections.abc import Iterable, Iterator

GOODBYE = "tschüss"


def questions(lines: Iterable[str]) -> Iterator[str]:
    for line in lines:
        question = line.strip()
        if question.lower() == GOODBYE:
            return
        if question:
            yield question
