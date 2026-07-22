"""
Logging and diagnostic module for Spark cluster sessions.
"""

import logging
import sys


def setup_logger(name="BankAnalytics"):
    """
    Configures standard application logger with stream handler.
    """
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        handler = logging.StreamHandler(sys.stdout)
        formatter = logging.Formatter('[%(asctime)s] [%(levelname)s] [%(name)s]: %(message)s')
        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger
