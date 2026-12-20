import pytest


@pytest.fixture
def stations() -> list[str]:
    return ["Berlin", "Hamburg", "Munich"]
