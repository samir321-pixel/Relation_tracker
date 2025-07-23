"""Provide the model representing preferences specific to a channel."""
from common.enums import BaseCharLenghts, ChannelPreferenceEnum
from common.models.base import BaseModel
from common.models.fields import SanitizedJSONField
from django.db.models import CASCADE, CharField, ForeignKey, TextChoices
from django.utils.translation import gettext_lazy as _

from .. import TimestampedModel
from .channel import Channel


class ChannelPreferenceChoice(TextChoices):
    """
    Represent a set of text choices for channel preferences.

    This class is used to define the choices available for channel preferences,
    each represented by a value and a label. It is built upon Django's TextChoices
    to provide enumerated constants that can be used for better code readability
    and maintainability.

    Attributes:
        FEATURE_GOLD: Represents the "Feature Gold" channel preference.
    """

    FEATURE_GOLD = ChannelPreferenceEnum.FEATURE_GOLD.value, _("Feature Gold")


class ChannelPreference(BaseModel, TimestampedModel):
    """Represent the preferences specific to a channel."""

    channel = ForeignKey(
        Channel, on_delete=CASCADE, help_text=_("Channel ID of the channel.")
    )

    key = CharField(
        _("Key of the preference."),
        max_length=BaseCharLenghts.CHAR_LEN_50,
        help_text=_("Key of the preference."),
        choices=ChannelPreferenceChoice.choices,
    )

    value = SanitizedJSONField(
        _("Value of the preference."),
        help_text=_("Value of the preference."),
    )

    class Meta:
        unique_together = (("channel", "key"),)
