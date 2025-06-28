"""This module defines a base model for the application."""
import uuid

from django.db import models
from django.utils.translation import gettext_lazy as _


class BaseModel(models.Model):
    """Base model that provides an UUID primary key and a class method to cast a UUID to a string."""

    id: models.UUIDField = models.UUIDField(
        primary_key=True, default=uuid.uuid4, verbose_name="ID", help_text=_("ID")
    )

    UUID_FIELDS_TO_STRING: list[str] = []

    class Meta:
        """Meta class for BaseModel providing additional configurations.

        Attributes:
            abstract (bool): Indicates that this is an abstract base class.
        """

        abstract: bool = True
