import json
import sys
from pathlib import Path

from loguru import logger

LOG_DIR = Path(__file__).parent / "logs"

logger.remove()
logger.add(
    sys.stderr,
    level="INFO",
    format="{time:HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
)
logger.add(
    LOG_DIR / "shop.log",
    level="DEBUG",
    rotation="500 B",
    retention=3,
    compression="zip",
    encoding="utf-8",
)
logger.add(LOG_DIR / "shop.jsonl", level="WARNING", serialize=True)


def ship(order_id: int) -> None:
    logger.debug("Packe Bestellung {}", order_id)
    if order_id % 3 == 0:
        logger.warning("Bestellung {} wartet auf Ware", order_id)
        return
    logger.info("Bestellung {} versendet", order_id)


for order_id in range(1, 7):
    ship(order_id)

print("Dateien in logs:")
for path in sorted(LOG_DIR.iterdir()):
    print(f"  {path.name}")

last_line = (LOG_DIR / "shop.jsonl").read_text(encoding="utf-8").splitlines()[-1]
record = json.loads(last_line)["record"]
print("Letzter JSON-Eintrag:", record["level"]["name"], record["message"])
