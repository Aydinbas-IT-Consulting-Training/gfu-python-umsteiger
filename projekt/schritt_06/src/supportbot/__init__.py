import logging

from supportbot.answers import ANSWERS, AnswerFileError, answer, load_answers

logger = logging.getLogger(__name__)


def main() -> None:
    logging.basicConfig(level=logging.INFO)
    try:
        answers = load_answers("answers.txt")
    except AnswerFileError as error:
        logger.warning(f"{error}, verwende die eingebauten Antworten")
        answers = ANSWERS
    question = input("Deine Frage: ")
    print(answer(question, answers))
