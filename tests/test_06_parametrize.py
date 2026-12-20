"""One test function, many cases: @pytest.mark.parametrize."""

import pytest

from weather.temperature import is_frost, to_fahrenheit


@pytest.mark.parametrize(
    "celsius, fahrenheit",
    [(0, 32), (100, 212), (-40, -40), (37.5, 99.5)],
)
def test_to_fahrenheit(celsius, fahrenheit):
    assert to_fahrenheit(celsius) == fahrenheit


@pytest.mark.parametrize(
    "celsius, expected",
    [
        pytest.param(-0.5, True, id="just below"),
        pytest.param(0.0, False, id="zero"),
    ],
)
def test_is_frost(celsius, expected):
    assert is_frost(celsius) == expected


# two parametrize decorators: every combination, here 2 x 2 = 4 tests
@pytest.mark.parametrize("low", [-10, -5])
@pytest.mark.parametrize("high", [5, 10])
def test_low_is_frost_high_is_not(low, high):
    assert is_frost(low) and not is_frost(high)
