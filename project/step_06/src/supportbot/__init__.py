from loguru import logger

from supportbot.answers import ANSWERS, AnswerFileError, answer, load_answers


def main() -> None:
    try:
        answers = load_answers("answers.txt")
    except AnswerFileError as error:
        logger.warning("{}, verwende die eingebauten Antworten", error)
        answers = ANSWERS
    question = input("Deine Frage: ")
    print(answer(question, answers))
