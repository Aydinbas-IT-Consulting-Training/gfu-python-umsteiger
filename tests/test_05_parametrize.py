import pytest

from weather.temperature import to_fahrenheit


@pytest.mark.parametrize(
    "celsius, fahrenheit",
    [(0, 32), (100, 212), (-40, -40), (37.5, 99.5)],
)
def test_to_fahrenheit(celsius, fahrenheit):
    assert to_fahrenheit(celsius) == fahrenheit
