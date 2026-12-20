# Fails on purpose: start it by name, uv run pytest tests/demo_failures.py
from weather.temperature import daily_range


def test_daily_range():
    assert daily_range([12.3, 18.1, 9.7]) == 8.4


def test_list():
    assert sorted([18.1, 9.7, 12.3]) == [9.7, 12.3, 18.0]


def test_dict():
    stations = {"Berlin": 2, "Hamburg": 1, "Munich": 4}
    assert stations == {"Berlin": 2, "Hamburg": 3, "Munich": 4}


def test_message():
    readings = []
    assert readings, "the station sent no readings"
