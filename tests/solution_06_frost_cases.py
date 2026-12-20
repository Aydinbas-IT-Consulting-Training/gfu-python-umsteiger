import pytest

from weather.temperature import is_frost


@pytest.mark.parametrize(
    "celsius, expected",
    [(-0.5, True), (0.0, False), (4.0, False)],
)
def test_is_frost(celsius, expected):
    assert is_frost(celsius) == expected
