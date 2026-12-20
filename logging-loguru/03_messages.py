import sys

from loguru import logger

logger.remove()
logger.add(sys.stderr, level="INFO", format="{level: <8} | {message}")

order_id, customer = 17, "Ada"
logger.info("Bestellung {} für {} angelegt", order_id, customer)
logger.info("Bestellung {order} angelegt", order=order_id)
logger.info(t"Bestellung {order_id} für {customer} angelegt")

payload = {"id": order_id}
logger.info(f"Empfangen: {payload}")
try:
    logger.info(f"Empfangen: {payload}", source="api")
except ValueError as error:
    print("ValueError:", str(error).splitlines()[0])
