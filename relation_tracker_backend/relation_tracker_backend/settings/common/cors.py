"""This module provides cors settings."""

from corsheaders.defaults import default_headers

from .base import env

CORS_ALLOW_CREDENTIALS = True
CORS_ORIGIN_WHITELIST = ["http://localhost:3000"]
ALLOWED_HOSTS = ["*"]
CORS_ORIGIN_ALLOW_ALL = env("CORS_ORIGIN_ALLOW_ALL", default=False)
CORS_ALLOW_HEADERS = list(default_headers) + [
    "acting_as",
    "temp-auth-signature",
    "correlation-id",
    "access-control-allow-origin",
]
