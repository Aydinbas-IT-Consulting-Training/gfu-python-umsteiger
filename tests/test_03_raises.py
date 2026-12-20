"""Expected exceptions are checked with pytest.raises."""

import pytest

from weather.temperature import daily_range, to_fahrenheit


def test_below_absolute_zero():
    with pytest.raises(ValueError, match="absolute zero"):
        to_fahrenheit(-300)


def test_inspect_the_exception():
    # with ... as error: the exception is in error.value after the block
    with pytest.raises(ValueError) as error:
        to_fahrenheit(-300)
    assert "-300" in str(error.value)


def test_empty_readings():
    # max() of an empty list raises ValueError, and so does daily_range
    with pytest.raises(ValueError):
        daily_range([])
