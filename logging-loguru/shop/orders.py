from loguru import logger


def place_order(item: str, quantity: int, stock: dict[str, int]) -> bool:
    available = stock.get(item, 0)
    if quantity > available:
        logger.warning("Nicht lieferbar: {} x {}, {} da", quantity, item, available)
        return False
    stock[item] = available - quantity
    logger.info("{} x {} bestellt", quantity, item)
    return True
