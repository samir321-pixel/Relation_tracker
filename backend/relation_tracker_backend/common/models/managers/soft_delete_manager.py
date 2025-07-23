"""This module provide definition for `SoftDeleteManager`."""
from django.db import models

from ..querysets import SoftDeleteQuerySet


class SoftDeleteManager(models.Manager):
    """SoftDeleteManager acts as a manager for models that support soft deletion."""

    use_for_related_fields: bool = True

    def __init__(
        self,
        *args: str,
        queryset_class: "models.Queryset" = SoftDeleteQuerySet,
        **kwargs: str
    ):
        """Initialize the SoftDeleteManager with optional parameters."""
        self.alive_only = kwargs.pop("alive_only", True)
        self.queryset_class = queryset_class
        super(SoftDeleteManager, self).__init__(*args, **kwargs)

    def get_queryset(self) -> "SoftDeleteQuerySet":
        """Return a queryset that filters objects based on the alive_only flag."""
        if self.alive_only:
            """Return a queryset that filters out soft-deleted objects."""
            return self.queryset_class(self.model).filter(is_deleted=False)
        else:
            """Return a queryset that includes all objects, including soft-deleted ones."""
            return self.queryset_class(self.model)

    # TODO: Add filter_by_users_role, filter_by_user, filter_by_account
