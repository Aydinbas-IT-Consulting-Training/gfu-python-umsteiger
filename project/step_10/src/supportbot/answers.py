import logging
from dataclasses import dataclass
from functools import wraps

logger = logging.getLogger(__name__)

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
    """The answers file is missing or has a broken line."""


def load_answers(filename: str) -> list[Answer]:
    answers = []
    try:
        with open(filename, encoding="utf-8") as file:
            for line in file:
                keyword, reply = line.split("=")
                answers.append(Answer(keyword.strip(), reply.strip()))
    except FileNotFoundError as error:
        raise AnswerFileError(f"{filename} fehlt") from error
    except ValueError as error:
        raise AnswerFileError(f"{filename}: kaputte Zeile {line.strip()!r}") from error
    return answers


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
    return "Dazu weiß ich noch nichts."
