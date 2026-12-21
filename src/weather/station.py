import json
from urllib.request import urlopen

from weather.temperature import is_frost


def fetch_readings(name: str) -> list[float]:
    """Download the latest readings of a weather station."""
    url = f"https://example.com/stations/{name}.json"
    with urlopen(url, timeout=10) as response:
        return json.load(response)["readings"]


def frost_warning(name: str) -> bool:
    return any(is_frost(value) for value in fetch_readings(name))
