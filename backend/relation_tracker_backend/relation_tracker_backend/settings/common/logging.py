"""This module configures logging for the Relation Tracker backend using Python's standard logging library."""
import logging

import structlog
from relation_tracker_app.core.logger.processors import PIILogScrubber

from .base import IS_PROD_ENV

logging.captureWarnings(True)

LOG_LEVEL_DEBUG: str = "DEBUG"
LOG_LEVEL_INFO: str = "INFO"
log_level: str = LOG_LEVEL_INFO if IS_PROD_ENV else LOG_LEVEL_DEBUG

LOGGING: dict = {
    "version": 1,
    "disable_existing_loggers": True,
    "formatters": {
        "django.server": {
            "()": structlog.stdlib.ProcessorFormatter,
            "processor": structlog.processors.JSONRenderer(),
        },
        "json": {
            "()": structlog.stdlib.ProcessorFormatter,
            "processor": structlog.processors.JSONRenderer(),
        },
        "celery_json": {
            "()": structlog.stdlib.ProcessorFormatter,
            "processor": structlog.processors.JSONRenderer(),
        },
        "celery_task_json": {
            "()": structlog.stdlib.ProcessorFormatter,
            "processor": structlog.processors.JSONRenderer(),
        },
        "verbose": {
            "format": (
                "%(asctime)s %(levelname)s %(name)s %(message)s "
                "[PID:%(process)d:%(threadName)s]"
            )
        },
    },
    "handlers": {
        "default": {
            "level": log_level,
            "class": "logging.StreamHandler",
            "formatter": "json",
        },
        "django.server": {
            "level": log_level,
            "class": "logging.StreamHandler",
            "formatter": "json",
        },
        "celery_app": {
            "level": log_level,
            "class": "logging.StreamHandler",
            "formatter": "celery_json",
        },
        "celery_task": {
            "level": log_level,
            "class": "logging.StreamHandler",
            "formatter": "celery_task_json",
        },
        "null": {
            "class": "logging.NullHandler",
        },
    },
    "loggers": {
        "django.server": {
            "handlers": ["django.server"],
            "level": log_level,
            "propagate": False,
        },
        "django.db.backends": {
            "handlers": ["django.server"],
            "level": log_level,
            "propagate": False,
        },
        "relation_tracker_backend_app.trace": {
            "handlers": ["celery_app"],
            "level": log_level,
            "propagate": False,
        },
        "celery.task": {
            "handlers": ["celery_task"],
            "level": log_level,
            "propagate": False,
        },
        "relation_tracker_backend_app": {
            "level": log_level,
            "handlers": ["default"],
            "propagate": False,
        },
        "relation_tracker_backend_app.graphql.errors.handled": {
            "handlers": ["default"],
            "level": log_level,
            "propagate": False,
        },
        "relation_tracker_backend_app.execution.utils": {
            "propagate": False,
            "handlers": ["null"],
        },
        "relation_tracker_backend_app.execution.executor": {
            "propagate": False,
            "handlers": ["null"],
        },
    },
}

structlog.configure(
    processors=[
        structlog.contextvars.merge_contextvars,
        structlog.stdlib.filter_by_level,
        structlog.processors.TimeStamper(fmt="iso"),
        PIILogScrubber.scrub,
        structlog.stdlib.add_logger_name,
        structlog.stdlib.add_log_level,
        structlog.stdlib.PositionalArgumentsFormatter(),
        structlog.processors.StackInfoRenderer(),
        structlog.processors.format_exc_info,
        structlog.processors.UnicodeDecoder(),
        structlog.stdlib.ProcessorFormatter.wrap_for_formatter,
    ],
    context_class=structlog.threadlocal.wrap_dict(dict),
    logger_factory=structlog.stdlib.LoggerFactory(),
    wrapper_class=structlog.stdlib.BoundLogger,
    cache_logger_on_first_use=True,
)
