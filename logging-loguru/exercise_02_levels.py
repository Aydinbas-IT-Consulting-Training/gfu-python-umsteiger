import sys

from loguru import logger

logger.remove()
logger.add(sys.stderr, level="SUCCESS", format="{level}: {message}")

logger.debug("Verbindung geöffnet")
logger.info("Bestellung 17 angelegt")
logger.success("Bestellung 17 bezahlt")
logger.warning("Lager knapp")

logger.add(sys.stderr, level="ERROR", format="{level}: {message}")
logger.error("Versand fehlgeschlagen")
