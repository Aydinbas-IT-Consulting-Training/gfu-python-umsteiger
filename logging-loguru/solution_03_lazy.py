import sys

from loguru import logger


def stock_report() -> str:
    print("Bericht wird berechnet")
    return "Kaffee: 10, Tee: 0"


logger.remove()
logger.add(sys.stderr, level="INFO", format="{level}: {message}")

logger.opt(lazy=True).debug("Bestand: {}", stock_report)
logger.opt(lazy=True).info("Bestand: {}", stock_report)
