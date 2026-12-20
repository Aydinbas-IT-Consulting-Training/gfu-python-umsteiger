import json
from urllib.request import urlopen

from weather.temperature import is_frost

STATION_URL = "https://example.com/stations/{name}.json"


def fetch_readings(name: str) -> list[float]:
    """Download the latest readings of a weather station."""
    with urlopen(STATION_URL.format(name=name), timeout=10) as response:
        return json.load(response)["readings"]


def frost_warning(name: str) -> bool:
    return any(is_frost(value) for value in fetch_readings(name))
