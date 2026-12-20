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


# stations comes from conftest.py in this folder
def test_three_stations(stations):
    assert len(stations) == 3
