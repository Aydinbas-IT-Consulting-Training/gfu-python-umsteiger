import pytest

from weather.temperature import daily_range


def test_daily_range():
    assert daily_range([12.3, 18.1, 9.7]) == pytest.approx(8.4)
