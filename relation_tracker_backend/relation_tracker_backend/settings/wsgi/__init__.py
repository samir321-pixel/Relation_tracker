"""WSGI config for releation tracker project."""

import os

from django.core.wsgi import get_wsgi_application

from relation_tracker_backend.settings.wsgi.health_check import health_check

os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    f"relation_tracker_backend.settings.{os.environ.get('ENV_NAME')}",
)
application = get_wsgi_application()
application = health_check(application, "/health")
