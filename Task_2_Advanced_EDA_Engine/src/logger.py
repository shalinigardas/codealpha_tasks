"""
logger.py

Enterprise Logging System

Creates execution logs for monitoring and debugging.
"""

import logging
from pathlib import Path


def setup_logger():

    log_path = Path("logs")
    log_path.mkdir(parents=True, exist_ok=True)

    logger = logging.getLogger("EnterpriseEDA")

    logger.setLevel(logging.INFO)

    if logger.handlers:

        return logger

    formatter = logging.Formatter(

        "%(asctime)s | %(levelname)s | %(message)s"

    )

    file_handler = logging.FileHandler(

        log_path / "execution.log",

        encoding="utf-8"

    )

    file_handler.setFormatter(formatter)

    console_handler = logging.StreamHandler()

    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)

    logger.addHandler(console_handler)

    return logger