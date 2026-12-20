"""Stands in for a third-party library that logs with the logging module."""

import logging

logger = logging.getLogger(__name__)


def charge(amount: float) -> None:
    logger.info(f"Belaste {amount:.2f} EUR")
    if amount > 1000:
        logger.warning("Betrag über dem Limit")
