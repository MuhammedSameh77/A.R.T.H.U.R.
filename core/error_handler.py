import logging


def handle_error(error: Exception, logger: logging.Logger):
    error_type = type(error).__name__
    logger.error("%s: %s", error_type, error)