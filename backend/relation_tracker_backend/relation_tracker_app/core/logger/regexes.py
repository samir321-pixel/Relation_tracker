"""This module provides regular expressions for matching various types of Personally Identifiable Information (PII)."""
import re

# Regular expression for email
EMAIL_REGEX = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")

# Regular expression for phone number (US-style formats)
PHONE_REGEX = re.compile(
    r"\b(?:\+?1\s*(?:[.-]\s*)?)?(?:\(?\d{3}\)?|\d{3})(?:\s*|\s*[-.]\s*)\d{3}(?:\s*|\s*[-.]\s*)\d{4}\b"
)

# Regular expression for phone number with extension
PHONE_EXT_REGEX = re.compile(
    r"\b(?:\+?1\s*(?:[.-]\s*)?)?(?:\(?\d{3}\)?|\d{3})(?:\s*|\s*[-.]\s*)\d{3}(?:\s*|\s*[-.]\s*)\d{4}"
    r"(?:\s*(?:x|ext\.?|extension)\s*\d{1,5})?\b",
    re.IGNORECASE,
)

CREDIT_CARD_REGEX = re.compile(
    r"\b(?:4[0-9]{12}(?:[0-9]{3})?"  # Visa
    r"|5[1-5][0-9]{14}"  # MasterCard
    r"|3[47][0-9]{13}"  # American Express
    r"|6(?:011|5[0-9]{2})[0-9]{12}"  # Discover
    r")\b"
)

# US ZIP code regex (5-digit or ZIP+4)
ZIP_CODE_REGEX = re.compile(r"\b\d{5}(?:-\d{4})?\b")
