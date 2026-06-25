"""
logger.py

Enterprise Logger
"""

import logging
from pathlib import Path


def setup_logger():

    Path("logs").mkdir(

        exist_ok=True

    )

    logging.basicConfig(

        filename="logs/execution.log",

        level=logging.INFO,

        format="%(asctime)s | %(levelname)s | %(message)s"

    )

    logger = logging.getLogger()

    logger.addHandler(

        logging.StreamHandler()

    )

    return logger