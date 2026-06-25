"""
logger.py
------------------------------------
Professional logging configuration
for Market Intelligence Data Pipeline
"""

import logging
from pathlib import Path


def setup_logger():

    # Create logs directory if it doesn't exist
    log_dir = Path("logs")
    log_dir.mkdir(exist_ok=True)

    # Log file
    log_file = log_dir / "market_intelligence.log"

    # Configure logger
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        handlers=[
            logging.FileHandler(log_file, encoding="utf-8"),
            logging.StreamHandler()
        ]
    )

    return logging.getLogger("MIDP")