import sys

from loguru import logger

from supportbot.answers import ANSWERS, answer
from supportbot.chat import GOODBYE, questions
from supportbot.sources import DictSource, FileSource, load_first


def main() -> None:
    logger.remove()
    logger.add(sys.stderr, level="INFO")
    answers = load_first([FileSource("answers.txt"), DictSource(ANSWERS)])
    print(f"Frag mich etwas. Ende mit '{GOODBYE}'.")
    for question in questions(sys.stdin):
        print(answer(question, answers))
