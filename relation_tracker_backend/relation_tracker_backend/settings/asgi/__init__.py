"""ASGI config for relation tracker chain project."""

import os

from django.core.asgi import get_asgi_application

from relation_tracker_backend.settings.asgi.health_check import health_check

os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    f"relation_tracker_backend.settings.{os.environ.get('ENV_NAME')}",
)
application = get_asgi_application()
application = health_check(application, "/health/")
