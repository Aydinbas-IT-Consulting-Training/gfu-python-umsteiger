import json
import logging
from dataclasses import dataclass
from functools import wraps
from pathlib import Path

logger = logging.getLogger(__name__)

UNKNOWN = "Dazu weiß ich noch nichts."

ANSWERS = {
    "passwort": "Dein Passwort änderst du unter Konto > Sicherheit.",
    "rechnung": "Deine Rechnungen findest du unter Konto > Rechnungen.",
}


@dataclass(frozen=True)
class Answer:
    keyword: str
    reply: str

    def matches(self, question: str) -> bool:
        return self.keyword in question.lower()


class AnswerFileError(Exception):
    """The answers file is missing or is not valid JSON."""


def load_answers(path: Path) -> list[Answer]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as error:
        raise AnswerFileError(f"{path} fehlt") from error
    except json.JSONDecodeError as error:
        raise AnswerFileError(f"{path}: kein gültiges JSON ({error})") from error
    return [Answer(keyword, reply) for keyword, reply in data.items()]


def logged(func):
    """Log the first argument and the result of each call at level DEBUG."""

    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        logger.debug(f"{func.__name__}({args[0]!r}) -> {result!r}")
        return result

    return wrapper


@logged
def answer(question: str, answers: list[Answer]) -> str:
    for item in answers:
        if item.matches(question):
            return item.reply
    return UNKNOWN


def keywords(answers: list[Answer]) -> list[str]:
    return sorted(item.keyword for item in answers)
