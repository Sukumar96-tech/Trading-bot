"""
Logging configuration for the trading bot application.
Sets up file and console logging with proper formatting and rotation.
"""

import logging
import os
from logging.handlers import RotatingFileHandler
from bot.constants import LOG_FILE, LOG_LEVEL, LOG_FORMAT


def setup_logging() -> logging.Logger:
    """
    Configure and setup logging for the trading bot.

    Creates a logger with both file and console handlers.
    File logging uses RotatingFileHandler to manage log file size.

    Returns:
        logging.Logger: Configured logger instance
    """
    # Ensure logs directory exists
    log_dir = os.path.dirname(LOG_FILE)
    if log_dir and not os.path.exists(log_dir):
        os.makedirs(log_dir, exist_ok=True)

    # Create logger
    logger = logging.getLogger("trading_bot")
    logger.setLevel(getattr(logging, LOG_LEVEL))

    # Prevent duplicate handlers if setup is called multiple times
    if logger.hasHandlers():
        return logger

    # Create formatter
    formatter = logging.Formatter(LOG_FORMAT)

    # File Handler with rotation
    # Rotate when file size reaches 5MB, keep 5 backup files
    file_handler = RotatingFileHandler(
        LOG_FILE, maxBytes=5 * 1024 * 1024, backupCount=5
    )
    file_handler.setLevel(getattr(logging, LOG_LEVEL))
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    # Console Handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(getattr(logging, LOG_LEVEL))
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    return logger


# Create a global logger instance
logger = setup_logging()
