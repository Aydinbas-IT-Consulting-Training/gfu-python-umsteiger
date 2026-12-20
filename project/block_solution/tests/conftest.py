import json
from pathlib import Path

import pytest

from supportbot.answers import Answer


@pytest.fixture
def answers() -> list[Answer]:
    return [
        Answer("passwort", "Konto > Sicherheit"),
        Answer("rechnung", "Konto > Rechnungen"),
    ]


@pytest.fixture
def answers_file(tmp_path) -> Path:
    path = tmp_path / "answers.json"
    data = {"lieferung": "Konto > Bestellungen"}
    path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    return path
