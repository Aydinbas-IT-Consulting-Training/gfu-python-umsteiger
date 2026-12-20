ANSWERS = {
    "passwort": "Dein Passwort änderst du unter Konto > Sicherheit.",
    "rechnung": "Deine Rechnungen findest du unter Konto > Rechnungen.",
}


def answer(question: str) -> str:
    for keyword, reply in ANSWERS.items():
        if keyword in question.lower():
            return reply
    return "Dazu weiß ich noch nichts."
