import pytest


@pytest.fixture
def readings() -> list[float]:
    return [12.3, 18.1, 9.7, 15.0]


def test_add_reading(readings):
    readings.append(-2.0)
    assert len(readings) == 5


def test_count(readings):
    assert len(readings) == 4
