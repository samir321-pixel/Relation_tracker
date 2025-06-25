"""This module provides a context manager for structured logging, allowing temporary binding of key-value pairs to the log event dictionary."""
from typing import Any, Optional, Type

from structlog.contextvars import bind_contextvars, unbind_contextvars


class LoggerContext:
    """
    A context manager that temporarily adds key-value pairs to the structured log event dictionary.

    Args:
        data (Dict[str, Any]): A dictionary of key-value pairs to add to the log event dictionary.

    Returns:
        None
    """

    def __init__(self, **kwargs: Any) -> None:
        """
        Initialize the LoggerContext with a dictionary of key-value pairs.

        Args:
            data (Dict[str, Any]): A dictionary of key-value pairs to add to the log event dictionary.
        """
        self.data: dict = kwargs

    def __enter__(self) -> dict:
        """
        Enter the runtime context and bind the context variables.

        Returns:
            Dict[str, Any]: The dictionary of key-value pairs used in the context.
        """
        bind_contextvars(**self.data)
        return self.data

    def __exit__(
        self,
        exc_type: Type["BaseException"],
        exc_value: Optional["BaseException"],
        exc_traceback: Optional[Any],
    ) -> None:
        """
        Exit the runtime context and unbind the context variables.

        Args:
            exc_type (Type[BaseException]): The exception type.
            exc_value (Optional[BaseException]): The exception value.
            exc_traceback (Optional[Any]): The traceback object.
        """
        unbind_contextvars(*self.data.keys())
