import inspect
import logging
import sys

from loguru import logger

from payment_client import charge


class InterceptHandler(logging.Handler):
    """Hands every record of the standard logging module over to loguru."""

    def emit(self, record: logging.LogRecord) -> None:
        try:
            level: str | int = logger.level(record.levelname).name
        except ValueError:
            level = record.levelno

        frame, depth = inspect.currentframe(), 0
        while frame:
            filename = frame.f_code.co_filename
            is_logging = filename == logging.__file__
            is_frozen = "importlib" in filename and "_bootstrap" in filename
            if depth > 0 and not (is_logging or is_frozen):
                break
            frame = frame.f_back
            depth += 1

        logger.opt(depth=depth, exception=record.exc_info).log(
            level, record.getMessage()
        )


def main() -> None:
    logger.remove()
    logger.add(sys.stderr, format="{level: <8} | {name}:{function} | {message}")
    logging.basicConfig(handlers=[InterceptHandler()], level=0, force=True)

    logger.info("Zahlung startet")
    charge(1250.0)


if __name__ == "__main__":
    main()
