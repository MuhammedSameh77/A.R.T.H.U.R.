from core.config import SYSTEM_NAME, SYSTEM_VERSION, DEBUG_MODE
from core.system_info import get_system_status
from core.logger import setup_logger
from core.error_handler import handle_error
from core.exceptions import ArthurError


def main():
    logger = setup_logger()

    try:
        logger.info(f"{SYSTEM_NAME} is starting.")
        logger.info(f"Version: {SYSTEM_VERSION}")
        logger.info(f"System status: {get_system_status()}")
        logger.debug(f"Debug mode: {DEBUG_MODE}")

    except ArthurError as error:
        handle_error(error, logger)


if __name__ == "__main__":
    main()