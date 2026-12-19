from supportbot.answers import answer


def test_keyword_is_found():
    assert answer("Wie ändere ich mein Passwort?") == (
        "Dein Passwort änderst du unter Konto > Sicherheit."
    )


def test_unknown_question():
    assert answer("Wie wird das Wetter?") == "Dazu weiß ich noch nichts."
