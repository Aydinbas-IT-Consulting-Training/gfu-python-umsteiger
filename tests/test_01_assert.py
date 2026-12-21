"""A test is a function whose name starts with test, checked with assert."""

from weather.temperature import is_frost, to_fahrenheit


def test_freezing_point():
    assert to_fahrenheit(0) == 32


def test_boiling_point():
    assert to_fahrenheit(100) == 212


def test_any_expression():
    # assert takes any expression that is true or false
    assert is_frost(-0.5)
    assert not is_frost(0)
    assert to_fahrenheit(-40) in [-40, 32]
    assert isinstance(to_fahrenheit(20), float)


def test_collections():
    # lists, dicts and sets compare by value, as everywhere in Python
    readings = [12.3, 18.1, 9.7]
    assert sorted(readings) == [9.7, 12.3, 18.1]
    assert {"Berlin": 2, "Hamburg": 1} == {"Hamburg": 1, "Berlin": 2}
    # <= on sets: subset, like containsAll() in Java
    assert {"Berlin", "Hamburg"} <= {"Berlin", "Hamburg", "Munich"}
