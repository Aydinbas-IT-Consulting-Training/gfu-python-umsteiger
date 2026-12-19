import logging
from dataclasses import dataclass
from typing import Protocol

from supportbot.answers import Answer, AnswerFileError, load_answers

logger = logging.getLogger(__name__)


class AnswerSource(Protocol):
    def load(self) -> list[Answer]: ...


@dataclass
class DictSource:
    answers: dict[str, str]

    def load(self) -> list[Answer]:
        return [Answer(keyword, reply) for keyword, reply in self.answers.items()]


@dataclass
class FileSource:
    filename: str

    def load(self) -> list[Answer]:
        return load_answers(self.filename)


def load_first(sources: list[AnswerSource]) -> list[Answer]:
    for source in sources:
        try:
            return source.load()
        except AnswerFileError as error:
            logger.warning(f"{error}, versuche die nächste Quelle")
    return []
