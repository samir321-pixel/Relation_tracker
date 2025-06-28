"""This module provides a context manager for structured logging in the Relation Tracker application."""
from common.logger import LoggerContext as CommonLoggerContext


class LoggerContext(CommonLoggerContext):
    """
    A context manager that temporarily adds key-value pairs to the structured log event dictionary.

    Inherits:
        CommonLoggerContext: The base logger context class.

    This class provides a context manager for structured logging, allowing temporary binding
    of key-value pairs to the log event dictionary.
    """
