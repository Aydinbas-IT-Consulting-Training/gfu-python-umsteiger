import pytest

from weather.temperature import to_fahrenheit


def test_a():
    with pytest.raises(ValueError, match="absolute zero"):
        to_fahrenheit(-300)


def test_b():
    with pytest.raises(ValueError, match="Absolute Zero"):
        to_fahrenheit(-300)


def test_c():
    with pytest.raises(Exception):
        to_fahrenheit(-300)


def test_d():
    with pytest.raises(ValueError):
        to_fahrenheit(-273.15)
