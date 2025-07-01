"""This module provides a base class for extending Enum with additional methods."""
import typing
from enum import Enum


class ExtendEnum(Enum):
    """Base class for extending Enum with additional methods."""

    @classmethod
    def list(cls) -> typing.List[str]:
        """Return a list of all enum values as strings."""
        return list(map(lambda c: c.value, cls))
