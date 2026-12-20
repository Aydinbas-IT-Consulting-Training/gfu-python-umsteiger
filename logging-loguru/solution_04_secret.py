import sys

from loguru import logger

logger.remove()
logger.add(sys.stderr, format="{level} | {message}", diagnose=False)


def connect(user: str, token: str) -> None:
    if not token.startswith("sk-"):
        raise ValueError(f"Token für {user} hat das falsche Format")


token = "geheim-4711"  # in a real program read from an environment variable
try:
    connect("shop", token)
except ValueError:
    logger.exception("Anmeldung fehlgeschlagen")
