from core.runtime_paths import get_app_root
import logging
from pathlib import Path
from logging.handlers import RotatingFileHandler

ROOT = get_app_root()

LOG_DIR = ROOT / "logs"
LOG_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / "security_audit.log"

logger = logging.getLogger("SHIVA_SECURITY")
logger.setLevel(logging.INFO)
logger.propagate = False

if not logger.handlers:

    handler = RotatingFileHandler(
        LOG_FILE,
        maxBytes=1048576,
        backupCount=3,
        encoding="utf-8"
    )

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )

    handler.setFormatter(formatter)
    logger.addHandler(handler)


def log_action(action, status):

    action = str(action).replace("\n", " ").replace("\r", " ")
    status = str(status).replace("\n", " ").replace("\r", " ")

    message = f"Action: {action} | Status: {status}"

    if status == "BLOCKED":
        logger.warning(message)
    else:
        logger.info(message)


if __name__ == "__main__":

    log_action("open notepad", "ALLOWED")
    log_action("take screenshot", "CONFIRMATION_REQUIRED")
    log_action("shutdown", "BLOCKED")
    log_action("unknown command", "NOT_AUTHORIZED")

    print("SHIVA AI Security Audit Logger Ready")
    print("Test logs created successfully")
    print("Log File:", LOG_FILE)