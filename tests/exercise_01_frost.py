from weather.temperature import is_frost


def check_frost():
    assert is_frost(-1)
