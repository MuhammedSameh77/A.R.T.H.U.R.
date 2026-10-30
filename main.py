
from core.config import SYSTEM_NAME, SYSTEM_VERSION, DEBUG_MODE
from core.system_info import get_system_status
from core.logger import setup_logger
from core.error_handler import handle_error
from core.exceptions import ArthurError
from core.diagnostics import run_system_diagnostics


def main():
    logger = setup_logger()

    try:
        logger.info("%s is starting.", SYSTEM_NAME)
        logger.info("Version: %s", SYSTEM_VERSION)
        logger.info("System status: %s", get_system_status())
        logger.debug("Debug mode: %s", DEBUG_MODE)

        logger.info("Running system diagnostics...")

        diagnostic_result = run_system_diagnostics()

        logger.info(
            "Overall system health: %s",
            diagnostic_result["diagnostic_report"]["overall_health"]
        )

        for component in diagnostic_result["diagnostic_report"]["components"]:
            logger.info(
                "%s: %.1f%% | %s | %s",
                component["name"],
                component["value"],
                component["status"],
                component["message"]
            )

    except ArthurError as error:
        handle_error(error, logger)

    except Exception as error:
        logger.exception("Unexpected error during startup: %s", error)


if __name__ == "__main__":
    main()
