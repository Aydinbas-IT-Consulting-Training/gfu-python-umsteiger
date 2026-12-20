import sys

from loguru import logger

from shop.orders import place_order


def main() -> None:
    logger.remove()
    logger.add(sys.stderr, level="INFO", format="{level: <8} | {name} | {message}")
    logger.enable("orders")

    stock = {"Kaffee": 12, "Tee": 0}
    place_order("Kaffee", 2, stock)
    place_order("Tee", 1, stock)
    logger.info("Restbestand: {}", stock)


if __name__ == "__main__":
    main()
