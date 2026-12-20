"""Tests grouped in classes: a class named Test..., no base class, no __init__."""

import pytest

from weather.temperature import daily_range, is_frost, to_fahrenheit


class TestToFahrenheit:
    def test_freezing_point(self):
        assert to_fahrenheit(0) == 32

    def test_below_absolute_zero(self):
        with pytest.raises(ValueError):
            to_fahrenheit(-300)


class TestReadings:
    # a fixture inside the class is only available to the tests of this class
    @pytest.fixture
    def readings(self) -> list[float]:
        return [3.5, -1.0, 7.5]

    def test_daily_range(self, readings):
        assert daily_range(readings) == 8.5

    def test_has_frost(self, readings):
        assert any(is_frost(value) for value in readings)
