"""This module defines the abstract base class for activity models."""
from typing import TYPE_CHECKING

from common.dataclasses import ActivityStatusEnum, BaseCharLenghts
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.utils.translation import gettext_lazy as _

if TYPE_CHECKING:
    from celery import Task


class ActivityModel(models.Model):
    """Abstract base class for activity models."""

    status = models.CharField(
        max_length=BaseCharLenghts.CHAR_LEN_25,
        choices=ActivityStatusEnum.choices(),
        default=ActivityStatusEnum.PENDING,
        help_text=_("Status of the activity."),
    )
    arguments = models.JSONField(
        blank=True, default=dict, null=True, help_text=_("Arguments for the activity.")
    )
    failure_reason = models.TextField(
        null=True, blank=True, help_text=_("Reason for activity failure.")
    )
    error_type = models.CharField(
        max_length=BaseCharLenghts.CHAR_LEN_250,
        null=True,
        blank=True,
        help_text=_("Type of error if any."),
    )
    task_id = models.UUIDField(
        _("Task ID"),
        null=True,
        blank=True,
        help_text=_(
            "Unique identifier for the celery task associated with this activity."
        ),
    )
    progress = models.SmallIntegerField(
        _("Indicates the creation progress of the activity."),
        help_text=_("Progress of the activity creation."),
        validators=[MaxValueValidator(100), MinValueValidator(0)],
        blank=True,
        null=True,
    )
    stack_trace = models.TextField(
        verbose_name=_("Stack Trace"),
        help_text=_("Stack trace of the activity if it failed."),
        blank=True,
        null=True,
    )
    result = models.JSONField(
        _("Activity Result"),
        help_text=_("Result of the activity."),
        blank=True,
        null=True,
    )

    class Meta:
        """Meta class for the ActivityModel abstract model."""

        abstract = True

    @classmethod
    def clone(cls) -> "Task":
        """Clone the activity model to create a new task."""
        raise NotImplementedError(
            "This method should be implemented in the subclass and return the corresponding celery task."
        )
