"""
Provide an enumeration for common error codes in the system.

This module defines a standard set of error codes meant to standardize how
errors are represented and handled across various components of the
application. These codes can be used for validation processes, UI feedback,
logging, or error response generation.
"""
from enum import Enum


class CommonErrorCode(Enum):
    """
    Define an enumeration for common error codes.

    This enumeration represents a set of standardized error codes that can
    be used across various parts of an application to indicate specific
    error conditions. Each error code is represented as a constant member
    of this enumeration.
    """

    REQUIRED = "required"
    UNIQUE = "unique"
    INVALID = "invalid"
    INVALID_DATE_FORMAT = "invalid_date_format"
    DATE_LESS_THAN_TODAY = "date_less_than_today"
    END_DATE_LESS_THAN_START_DATE = "end_date_less_than_start_date"
