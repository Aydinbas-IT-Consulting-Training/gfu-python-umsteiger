from collections import Counter
from collections.abc import Iterable, Iterator
from pathlib import Path

from supportbot.answers import Answer

UNANSWERED = "(ohne Antwort)"


def logged_questions(path: Path) -> Iterator[str]:
    """Yield the questions of a chat log with lines 'YYYY-MM-DD HH:MM;question'."""
    for line in path.read_text(encoding="utf-8").splitlines():
        _, question = line.split(";", maxsplit=1)
        yield question


def find_keyword(question: str, answers: list[Answer]) -> str:
    for item in answers:
        if item.matches(question):
            return item.keyword
    return UNANSWERED


def count_keywords(questions: Iterable[str], answers: list[Answer]) -> Counter[str]:
    return Counter(find_keyword(question, answers) for question in questions)
