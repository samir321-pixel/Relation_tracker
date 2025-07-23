"""This module provides the `StorageObjectExtensionEnum` class."""
from .extend_enum import ExtendEnum


class StorageObjectExtensionEnum(ExtendEnum):
    """Contains file extensions for storage objects."""

    CSV = "csv"
    EXCEL = "xlsx"
    TSV = "tsv"
    PDF = "pdf"
    TXT = "txt"
