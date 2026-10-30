from core.config import SYSTEM_NAME, SYSTEM_VERSION, DEBUG_MODE
from core.system_info import get_system_status
from core.logger import setup_logger

def main():
    logger = setup_logger()

    logger.info(f"{SYSTEM_NAME} is starting.")
    logger.info(f"Version: {SYSTEM_VERSION}")
    logger.info(f"System status: {get_system_status()}")
    logger.debug(f"Debug mode: {DEBUG_MODE}")


if __name__ == "__main__":
    main()