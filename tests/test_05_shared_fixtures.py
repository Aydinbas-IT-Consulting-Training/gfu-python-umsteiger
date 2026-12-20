"""Fixtures from conftest.py and fixtures with a scope."""

import pytest


# stations comes from conftest.py in this folder, no import needed
def test_three_stations(stations):
    assert len(stations) == 3


@pytest.fixture(scope="module")
def station_list():
    # scope="module": created once for all tests of this file, not per test
    print("load station list")
    return ["Berlin", "Hamburg"]


def test_first_station(station_list):
    assert station_list[0] == "Berlin"


def test_second_station(station_list):
    assert station_list[1] == "Hamburg"
