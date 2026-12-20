from weather.temperature import read_readings


def test_skips_blank_lines(tmp_path):
    path = tmp_path / "readings.txt"
    path.write_text("12.3\n\n18.1\n", encoding="utf-8")
    assert read_readings(path) == [12.3, 18.1]
