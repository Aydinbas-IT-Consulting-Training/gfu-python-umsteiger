import pytest
from loguru import logger


@pytest.fixture(autouse=True)
def propagate_logs(request):
    """Sends loguru messages to the handlers of pytest, so caplog sees them."""
    plugin = request.config.pluginmanager.getplugin("logging-plugin")
    logger.remove()
    handler_ids = [
        logger.add(handler, format="{message}", level=0)
        for handler in [
            plugin.caplog_handler,
            plugin.log_cli_handler,
            plugin.report_handler,
        ]
    ]
    yield
    for handler_id in handler_ids:
        logger.remove(handler_id)


@pytest.fixture(autouse=True)
def shop_logging():
    """Turns on the log messages of the shop package for each test."""
    logger.enable("shop")
    yield
    logger.disable("shop")
