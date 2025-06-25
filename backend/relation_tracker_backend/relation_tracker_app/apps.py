"""This module defines the configuration for the `relation_tracker_app` Django application."""
from django.apps import AppConfig


class RelationTrackerAppConfig(AppConfig):
    """
    Configuration class for the Relation Tracker App.

    Attributes:
        default_auto_field (str): The default field type for auto-generated primary keys.
        name (str): The full Python path to the application.
    """

    default_auto_field = "django.db.models.BigAutoField"
    name = "relation_tracker_app"
