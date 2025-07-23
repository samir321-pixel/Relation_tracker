"""This module provides a custom QuerySet for soft-deleted models."""
from typing import Any

from django.db import models


class SoftDeleteQuerySet(models.QuerySet):
    """Custom QuerySet for soft-deleted models."""

    def delete(self) -> Any:
        """
        Soft delete the selected objects.

        This method is a hook for customised delete behaviour. In this
        implementation, the selected objects are simply marked as deleted using
        the ``is_deleted`` model field. The objects are not actually deleted from
        the database, which is the case with the default ``delete()`` method.

        Returns:
            Any: The result of the update operation.
        """
        return super().update(**self.model.get_delete_payload())

    def erase(self) -> tuple[Any, Any]:
        """
        Hard delete the selected objects.

        This method is a hook for customised delete behaviour. In this
        implementation, the selected objects are actually deleted from the
        database, which is the opposite of the default ``delete()`` method.

        Returns:
            Any: The result of the delete operation.
        """
        return super().delete()

    def alive(self) -> "models.QuerySet":
        """
        Return a query set that filters out soft-deleted objects.

        This method is a hook for customised delete behaviour. In this
        implementation, the selected objects are filtered based on the
        ``is_deleted`` model field.

        Returns:
            SoftDeleteQuerySet: The filtered query set.
        """
        return self.filter(**self.model.get_rollback_payload())

    def dead(self) -> "models.QuerySet":
        """
        Return a query set that filters out non-soft-deleted objects.

        This method is a hook for customised delete behaviour. In this
        implementation, the selected objects are filtered based on the
        ``is_deleted`` model field.

        Returns:
            SoftDeleteQuerySet: The filtered query set.
        """
        return self.exclude(**self.model.get_rollback_payload())

    def rollback(self) -> Any:
        """
        Roll back (or undelete) the selected objects.

        This method is a hook for customised delete behaviour. In this
        implementation, the selected objects are updated to set the
        ``is_deleted`` model field to ``False``.

        Returns:
            int: The count of records updated.
        """
        return super().update(**self.model.get_rollback_payload())
