from supportbot.answers import answer


def main() -> None:
    question = input("Deine Frage: ")
    print(answer(question))
