"""
utils.py

Utility functions used across the project.
"""

from datetime import datetime


def current_timestamp():
    return datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )


def safe_float(value):
    try:
        return float(value)
    except Exception:
        return 0.0