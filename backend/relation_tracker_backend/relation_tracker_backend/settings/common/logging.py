"""This module configures logging for the Relation Tracker backend using Python's standard logging library."""
import logging

import structlog

from .base import IS_PROD_ENV

logging.captureWarnings(True)

LOG_LEVEL_DEBUG: str = "DEBUG"
LOG_LEVEL_INFO: str = "INFO"

log_level: str = LOG_LEVEL_INFO if IS_PROD_ENV else LOG_LEVEL_DEBUG
LOGGING: dict = {
    "version": 1,  # Specifies the version of the logging configuration schema
    "disable_existing_loggers": False,  # Do not disable existing loggers
    # Define formatters to format the log messages
    "formatters": {
        "verbose": {  # A verbose formatter with detailed information
            "format": "{levelname} {asctime} {module} {message}",  # The format string
            "style": "{",  # The style to use for the format string
        },
        "structlog": {  # Formatter for structlog integration
            "()": structlog.stdlib.ProcessorFormatter,  # Use ProcessorFormatter for structlog
            "processor": structlog.processors.JSONRenderer(),  # Render logs as JSON
        },
    },
    # Define handlers to handle the log messages
    "handlers": {
        "console": {  # Console handler for outputting logs to the console
            "class": "logging.StreamHandler",  # Use the StreamHandler class
            "formatter": "structlog",  # Use the structlog formatter
        },
    },
    # Root logger configuration
    "root": {
        "handlers": ["console"],  # Use the console handler for root logger
        "level": log_level,  # Set the logging level based on the environment
    },
    # Specific logger configurations
    "loggers": {
        "django": {  # Logger configuration for Django
            "handlers": ["console"],  # Use the console handler
            "level": log_level,  # Set the logging level
            "propagate": False,  # Do not propagate to parent loggers
        },
        "relation_tracker_app": {  # Logger configuration for relation_tracker_app
            "handlers": ["console"],  # Use the console handler
            "level": log_level,  # Set the logging level
            "propagate": False,  # Do not propagate to parent loggers
        },
    },
}

structlog.configure(
    processors=[
        structlog.contextvars.merge_contextvars,
        structlog.stdlib.filter_by_level,
        structlog.processors.TimeStamper(fmt="iso"),
        structlog.stdlib.add_logger_name,
        structlog.stdlib.add_log_level,
        structlog.stdlib.PositionalArgumentsFormatter(),
        structlog.processors.StackInfoRenderer(),
        structlog.processors.UnicodeDecoder(),
        structlog.processors.format_exc_info,
        structlog.stdlib.ProcessorFormatter.wrap_for_formatter,
    ],
    context_class=structlog.threadlocal.wrap_dict(dict),
    logger_factory=structlog.stdlib.LoggerFactory(),
    wrapper_class=structlog.stdlib.BoundLogger,
    cache_logger_on_first_use=True,
)
