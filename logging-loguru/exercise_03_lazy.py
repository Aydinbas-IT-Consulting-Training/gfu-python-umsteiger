import sys

from loguru import logger


def stock_report() -> str:
    print("Bericht wird berechnet")
    return "Kaffee: 10, Tee: 0"


logger.remove()
logger.add(sys.stderr, level="INFO", format="{level}: {message}")

logger.debug("Bestand: {}", stock_report())
logger.debug(f"Bestand: {stock_report()}")
