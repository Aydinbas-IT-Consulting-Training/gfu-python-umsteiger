"""Markers: skip, skipif, xfail and markers of your own."""

import os

import pytest

from weather import station
from weather.temperature import daily_range


@pytest.mark.skip(reason="station Munich is offline")
def test_munich():
    assert False


@pytest.mark.skipif("ONLINE_TESTS" not in os.environ, reason="online tests are off")
def test_real_station():
    assert station.fetch_readings("Berlin")


@pytest.mark.xfail(raises=ValueError, reason="empty days are not handled yet")
def test_empty_day_has_no_range():
    assert daily_range([]) == 0


# a marker of your own, registered in pyproject.toml; select with -m slow
@pytest.mark.slow
def test_whole_year():
    readings = [float(day % 30) for day in range(365)]
    assert daily_range(readings) == 29
