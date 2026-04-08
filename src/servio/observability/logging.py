"""Logging configuration helpers."""
from __future__ import annotations

import logging
from typing import Any


def configure_logging(service_name: str) -> logging.Logger:
    """Configure and return a basic service logger."""
    logger = logging.getLogger(service_name)
    if not logger.handlers:
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            "%(asctime)s %(levelname)s %(name)s %(message)s"
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
    logger.setLevel(logging.INFO)
    return logger


def bind_context(logger: logging.Logger, **context: Any) -> logging.Logger:
    """Return the same logger; placeholder for structlog-style context binding."""
    return logger
