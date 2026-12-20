"""Fixtures that come with pytest: tmp_path, capsys, monkeypatch."""

from weather import station
from weather.temperature import print_summary, read_readings


def test_read_readings(tmp_path):
    # tmp_path: a new, empty directory for this test
    path = tmp_path / "readings.txt"
    path.write_text("12.3\n\n18.1\n", encoding="utf-8")
    assert read_readings(path) == [12.3, 18.1]


def test_print_summary(capsys):
    # capsys: catches what the code prints
    print_summary([12.3, 18.1, 9.7])
    assert capsys.readouterr().out == "3 readings, from 9.7 to 18.1\n"


def test_frost_warning(monkeypatch):
    # monkeypatch: replaces fetch_readings for this test only, no network
    monkeypatch.setattr(station, "fetch_readings", lambda name: [3.0, -1.5])
    assert station.frost_warning("Berlin")
