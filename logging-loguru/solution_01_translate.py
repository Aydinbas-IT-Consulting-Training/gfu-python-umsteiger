from loguru import logger

order_id, customer, total = 17, "Ada", 1250.0

logger.info("Bestellung {} für {} angelegt", order_id, customer)
if total > 1000:
    logger.warning("Große Bestellung {}: {} EUR", order_id, total)
