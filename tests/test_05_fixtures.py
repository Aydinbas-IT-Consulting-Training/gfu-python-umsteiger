"""Fixtures provide test data; a test asks for one by naming it as a parameter."""

import pytest

from weather.temperature import daily_range, is_frost


@pytest.fixture
def readings() -> list[float]:
    return [12.3, 18.1, 9.7, 15.0]


def test_daily_range(readings):
    assert daily_range(readings) == pytest.approx(8.4)


def test_frost_free(readings):
    assert [value for value in readings if is_frost(value)] == []


@pytest.fixture
def connection():
    print("open connection")
    yield "connection"
    print("close connection")


def test_query(connection):
    print("test uses", connection)


@pytest.fixture
def cold_readings(readings) -> list[float]:
    # a fixture can ask for another fixture, like a test
    return [value - 15 for value in readings]


def test_cold_readings(cold_readings):
    assert any(is_frost(value) for value in cold_readings)
