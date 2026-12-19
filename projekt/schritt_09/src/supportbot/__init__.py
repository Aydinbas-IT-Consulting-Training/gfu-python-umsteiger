import logging

from supportbot.answers import ANSWERS, answer
from supportbot.sources import DictSource, FileSource, load_first


def main() -> None:
    logging.basicConfig(level=logging.INFO)
    answers = load_first([FileSource("answers.txt"), DictSource(ANSWERS)])
    question = input("Deine Frage: ")
    print(answer(question, answers))
