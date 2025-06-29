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

    @staticmethod
    def get_delete_payload() -> dict[str, str]:
        """
        Get the payload for the soft delete operation.

        Returns:
            dict[str, Any]: A dictionary containing the deletion payload.
        """
        return {
            "is_deleted": True,
            "deleted_at": timezone.now(),
        }

    @staticmethod
    def get_rollback_payload() -> dict[str, bool | None]:
        """
        Get the payload for rolling back a soft delete operation.

        Returns:
            dict[str, None | bool]: A dictionary containing the rollback payload.
        """
        return {
            "is_deleted": False,
            "deleted_at": None,
        }

    def delete(self, *args: str, **kwargs: str) -> None:
        """
        Soft delete the model instance.

        Args:
            *args (str): Positional arguments to pass to the save method.
            **kwargs (str): Keyword arguments to pass to the save method.

        Returns:
            None
        """
        for attr, value in SoftDeleteModelMixin.get_delete_payload().items():
            setattr(self, attr, value)
            self.save(*args, **kwargs)

    def erase(self, *args: str, **kwargs: str) -> int:
        """
        Hard delete the model instance.

        Args:
            *args (str): Positional arguments to pass to the delete method.
            **kwargs (str): Keyword arguments to pass to the delete method.

        Returns:
            int: The number of objects deleted.
        """
        return super().delete(*args, **kwargs)

    def restore(self, *args: str, **kwargs: str) -> None:
        """
        Restore the soft-deleted model instance.

        Args:
            *args (str): Positional arguments to pass to the save method.
            **kwargs (str): Keyword arguments to pass to the save method.

        Returns:
            None
        """
        for attr, value in SoftDeleteModelMixin.get_rollback_payload().items():
            setattr(self, attr, value)
            self.save(*args, **kwargs)
