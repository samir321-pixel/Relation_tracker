"""
Define enumeration for storage-related error codes.

This module provides an enumeration class for representing specific
error codes that might occur during storage operations. These codes
enable developers to identify and manage storage-specific errors in
a streamlined manner.

Classes:
    StorageErrorCode: Enumeration for various storage error codes.
"""
from enum import Enum


class StorageErrorCode(Enum):
    """
    Represent error codes used in storage operations.

    This enumeration defines constants for various error codes that may be
    encountered during storage-related operations. These constants provide an
    easy-to-use mechanism for developers to handle specific error cases.
    """

    UNIQUE = "unique"
    INVALID = "invalid"
