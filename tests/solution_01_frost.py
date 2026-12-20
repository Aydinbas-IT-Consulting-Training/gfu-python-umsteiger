from weather.temperature import is_frost


def test_frost():
    assert is_frost(-1)
