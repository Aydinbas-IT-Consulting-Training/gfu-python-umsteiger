from dataclasses import dataclass
from pathlib import Path
from typing import Protocol

from loguru import logger

from supportbot.answers import Answer, AnswerFileError, load_answers


class AnswerSource(Protocol):
    def load(self) -> list[Answer]: ...


@dataclass
class DictSource:
    answers: dict[str, str]

    def load(self) -> list[Answer]:
        return [Answer(keyword, reply) for keyword, reply in self.answers.items()]


@dataclass
class FileSource:
    path: Path

    def load(self) -> list[Answer]:
        return load_answers(self.path)


def load_first(sources: list[AnswerSource]) -> list[Answer]:
    for source in sources:
        try:
            return source.load()
        except AnswerFileError as error:
            logger.warning("{}, versuche die nächste Quelle", error)
    return []
