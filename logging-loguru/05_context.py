import sys

from loguru import logger

logger.remove()
logger.add(sys.stderr, format="{level: <8} | {extra} | {message}")


def check_stock(item: str) -> None:
    logger.info("Prüfe Lager für {}", item)


def handle_request(request_id: str, items: list[str]) -> None:
    with logger.contextualize(request_id=request_id):
        logger.info("Anfrage beginnt")
        for item in items:
            check_stock(item)


payment_logger = logger.bind(component="payment")
payment_logger.info("Zahlung geprüft")
handle_request("r-101", ["Kaffee", "Tee"])
logger.info("Ohne Kontext")
