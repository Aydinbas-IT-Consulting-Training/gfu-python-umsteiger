import pytest

from weather.temperature import to_fahrenheit


def test_below_absolute_zero():
    with pytest.raises(ValueError, match="absolute zero"):
        to_fahrenheit(-300)
