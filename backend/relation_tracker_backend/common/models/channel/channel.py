"""This module defines the Channel model, representing a communication Channel within the system."""
from common.enums import BaseCharLenghts
from common.models.base import BaseModel
from common.models.mixins import SoftDeleteModelMixin
from django.db.models import BooleanField, CharField
from django.utils.translation import gettext_lazy as _


class Channel(SoftDeleteModelMixin, BaseModel):
    """Represent a communication Channel within the system."""

    name = CharField(
        _("Name of the channel."),
        max_length=BaseCharLenghts.CHAR_LEN_250,
        help_text=_("Name of the channel."),
    )

    is_default = BooleanField(
        _("Is Default."),
        help_text=_("Default channel."),
        default=False,
    )

    class Meta:
        app_label = "common"

    def save(self, *args: tuple, **kwargs: dict) -> None:
        """
        Validate and saves the current instance of the object.

        Args:
            *args (tuple): Variable length argument list passed to the save method.
            **kwargs (dict): Arbitrary keyword arguments passed to the save method.

        Raises:
            ValueError: If attempting to save a new default channel when one already
            exists.

        Returns:
            None
        """
        if (
            self.is_default
            and Channel.objects.filter(is_default=True).exclude(id=self.id).exists()
        ):
            raise ValueError("Default channel already exists.")
        super().save(*args, **kwargs)
