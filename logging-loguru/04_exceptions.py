import sys

from loguru import logger

logger.remove()
logger.add(sys.stderr, format="{level: <8} | {message}", diagnose=True)


def average_price(total: float, count: int) -> float:
    return total / count


try:
    average_price(30.0, 0)
except ZeroDivisionError:
    logger.exception("Durchschnitt nicht berechenbar")


@logger.catch
def report(prices: list[float]) -> None:
    average = average_price(sum(prices), len(prices))
    logger.info("Durchschnitt: {}", average)


report([])
logger.info("Das Programm läuft weiter")
