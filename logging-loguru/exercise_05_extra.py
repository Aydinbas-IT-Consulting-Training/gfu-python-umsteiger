import sys

from loguru import logger

logger.remove()
logger.add(sys.stderr, format="{level} | {extra[order_id]} | {message}")

logger.info("Shop startet")
with logger.contextualize(order_id=17):
    logger.info("Bestellung angelegt")
