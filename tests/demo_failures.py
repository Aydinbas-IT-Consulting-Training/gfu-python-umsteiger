# Fails on purpose: start it by name, uv run pytest tests/demo_failures.py
from weather.temperature import daily_range


def test_daily_range():
    assert daily_range([12.3, 18.1, 9.7]) == 8.4
