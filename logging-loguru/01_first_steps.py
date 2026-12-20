from loguru import logger

stock = {"Kaffee": 12, "Tee": 0}
for item, quantity in [("Kaffee", 2), ("Tee", 1)]:
    if stock[item] < quantity:
        logger.warning("Nicht lieferbar: {} x {}, {} da", quantity, item, stock[item])
        continue
    stock[item] -= quantity
    logger.info("{} x {} entnommen", quantity, item)
logger.debug("Bestand: {}", stock)
logger.trace("Diese Zeile erscheint nicht")
logger.success("Alle Bestellungen bearbeitet")
