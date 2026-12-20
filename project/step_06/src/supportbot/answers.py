ANSWERS = {
    "passwort": "Dein Passwort änderst du unter Konto > Sicherheit.",
    "rechnung": "Deine Rechnungen findest du unter Konto > Rechnungen.",
}


class AnswerFileError(Exception):
    """The answers file is missing or has a broken line."""


def load_answers(filename: str) -> dict[str, str]:
    answers = {}
    try:
        with open(filename, encoding="utf-8") as file:
            for line in file:
                keyword, reply = line.split("=")
                answers[keyword.strip()] = reply.strip()
    except FileNotFoundError as error:
        raise AnswerFileError(f"{filename} fehlt") from error
    except ValueError as error:
        raise AnswerFileError(f"{filename}: kaputte Zeile {line.strip()!r}") from error
    return answers


def answer(question: str, answers: dict[str, str]) -> str:
    for keyword, reply in answers.items():
        if keyword in question.lower():
            return reply
    return "Dazu weiß ich noch nichts."
