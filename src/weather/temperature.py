from pathlib import Path

ABSOLUTE_ZERO = -273.15


def to_fahrenheit(celsius: float) -> float:
    if celsius < ABSOLUTE_ZERO:
        raise ValueError(f"below absolute zero: {celsius}")
    return celsius * 9 / 5 + 32


def is_frost(celsius: float) -> bool:
    return celsius < 0


def daily_range(readings: list[float]) -> float:
    return max(readings) - min(readings)


def read_readings(path: Path) -> list[float]:
    lines = path.read_text(encoding="utf-8").splitlines()
    return [float(line) for line in lines if line.strip()]


def print_summary(readings: list[float]) -> None:
    print(f"{len(readings)} readings, from {min(readings)} to {max(readings)}")
