"""Floating point numbers are compared with pytest.approx."""

import pytest

from weather.temperature import daily_range, to_fahrenheit


def test_daily_range():
    assert daily_range([12.3, 18.1, 9.7]) == pytest.approx(8.4)


def test_whole_list():
    # approx also takes a list (or a dict) and compares every value
    values = [to_fahrenheit(celsius) for celsius in [36.6, 38.5]]
    assert values == pytest.approx([97.88, 101.3])


def test_own_tolerance():
    # rel: relative to the expected value, abs: absolute
    assert to_fahrenheit(21.7) == pytest.approx(71, abs=0.1)
