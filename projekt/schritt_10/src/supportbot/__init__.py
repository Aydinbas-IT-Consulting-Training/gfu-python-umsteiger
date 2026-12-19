import logging
import sys

from supportbot.answers import ANSWERS, answer
from supportbot.chat import GOODBYE, questions
from supportbot.sources import DictSource, FileSource, load_first


def main() -> None:
    logging.basicConfig(level=logging.INFO)
    answers = load_first([FileSource("answers.txt"), DictSource(ANSWERS)])
    print(f"Frag mich etwas. Ende mit '{GOODBYE}'.")
    for question in questions(sys.stdin):
        print(answer(question, answers))
