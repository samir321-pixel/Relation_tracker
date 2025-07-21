"""This module defines a base model for time stamped models."""
from django.db.models import DateTimeField, Model
from django.utils.translation import gettext_lazy as _


class TimestampedModel(Model):
    """Base model for time stamped models."""

    created_at = DateTimeField(
        auto_now_add=True,
        editable=False,
        help_text=_("Timestamp at which the object was created."),
    )
    updated_at = DateTimeField(
        auto_now=True,
        editable=False,
        help_text=_("Timestamp at which the object was last updated."),
    )
    deleted_at = DateTimeField(
        null=True,
        blank=True,
        editable=False,
        help_text=_("Timestamp at which the object was deleted."),
    )

    class Meta:
        abstract = True
