import pytest

from weather.temperature import to_fahrenheit


def test_fever():
    assert to_fahrenheit(38.5) == pytest.approx(101.2)
