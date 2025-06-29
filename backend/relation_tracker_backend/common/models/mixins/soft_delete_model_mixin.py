"""This module provides a mixin for soft deletion functionality in Django models."""
from django.db import models
from django.utils import timezone
from django.utils.translation import gettext_lazy as _

from ..managers import SoftDeleteManager


class SoftDeleteModelMixin(models.Model):
    """Abstract base class for models that support soft deletion."""

    is_deleted = models.BooleanField(
        default=False,
        help_text=_("Flag representing whether the object is deleted."),
    )
    deleted_at = models.DateTimeField(
        null=True,
        blank=True,
        help_text=_("Timestamp when the object was deleted."),
    )
    objects = SoftDeleteManager()
    all_objects = SoftDeleteManager(alive_only=False)

    class Meta:
        """Meta class for the SoftDeleteModelMixin abstract model."""

        abstract: bool = True
