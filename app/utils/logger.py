"""Logging configuration."""

import sys
from pathlib import Path
from loguru import logger as loguru_logger

# Track if logger has been configured
_logger_configured = False


def get_logger(name: str):
    """Get configured logger instance.

    Args:
        name: Logger name

    Returns:
        Configured logger instance
    """
    global _logger_configured

    if not _logger_configured:
        # Remove default handler only once
        loguru_logger.remove()

        # Add console handler
        loguru_logger.add(
            sys.stderr,
            format="<level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>",
            level="INFO",
        )

        # Add file handler
        log_dir = Path("logs")
        log_dir.mkdir(exist_ok=True)
        loguru_logger.add(
            log_dir / "app.log",
            format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
            level="DEBUG",
            rotation="500 MB",
        )

        _logger_configured = True

    return loguru_logger.bind(name=name)
