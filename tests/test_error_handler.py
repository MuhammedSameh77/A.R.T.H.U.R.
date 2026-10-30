import logging

from core.error_handler import handle_error


def test_handle_error_logs_message(caplog):
    logger = logging.getLogger("test_alfred")

    with caplog.at_level(logging.ERROR):
        handle_error(ValueError("Test error"), logger)

    assert "ValueError: Test error" in caplog.text