
from core.config import SYSTEM_NAME, SYSTEM_VERSION, DEBUG_MODE
from core.system_info import get_system_status
from core.logger import setup_logger
from core.error_handler import handle_error
from core.exceptions import ArthurError
from core.diagnostics import run_system_diagnostics


def main():
    logger = setup_logger()

    try:
        logger.info(f"{SYSTEM_NAME} is starting.")
        logger.info(f"Version: {SYSTEM_VERSION}")
        logger.info(f"System status: {get_system_status()}")
        logger.debug(f"Debug mode: {DEBUG_MODE}")

        logger.info("Running system diagnostics...")

        diagnostic_report = run_system_diagnostics()

        logger.info("System metrics: %s", diagnostic_report["system_metrics"])
        logger.info(
            "Health assessment: %s",
            diagnostic_report["health_assessment"]
        )

        logger.info(
            "Overall system health: %s",
            diagnostic_report["health_assessment"]["overall"]
        )

    except ArthurError as error:
        handle_error(error, logger)

    except Exception as error:
        logger.exception("Unexpected error during startup: %s", error)


if __name__ == "__main__":
    main()
