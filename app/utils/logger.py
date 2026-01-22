# lib
import logging
import os

LOG_DIR = "app/logs"
os.makedirs(LOG_DIR, exist_ok=True)

LOG_FILE = os.path.join(LOG_DIR, "auth_api.log")

logger = logging.getLogger("auth_api")
logger.setLevel(logging.INFO)

# prevent duplicate logs
logger.propagate = False

# formatter
formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")

# console handler
console_handler = logging.StreamHandler()
console_handler.setFormatter(formatter)

# file handler
file_handler = logging.FileHandler(LOG_FILE)
file_handler.setFormatter(formatter)

# attach handlers only once
if not logger.handlers:
    logger.addHandler(console_handler)
    logger.addHandler(file_handler)