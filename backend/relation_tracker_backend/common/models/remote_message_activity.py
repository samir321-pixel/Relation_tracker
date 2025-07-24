"""This module defines a model for remote message activities."""
from common.models import ActivityModel
from common.models.base import BaseModel
from common.models.time_stamped_model import TimestampedModel
from django.contrib.postgres.indexes import GinIndex
from django.core.serializers.json import DjangoJSONEncoder
from django.db.models import JSONField
from django.utils.translation import gettext_lazy as _


class RemoteMessageActivity(ActivityModel, BaseModel, TimestampedModel):
    """Model for remote message activities."""

    json_data = JSONField(
        blank=True,
        null=True,
        default=dict,
        encoder=DjangoJSONEncoder,
        help_text=_("JSON data"),
    )

    class Meta:
        app_label = "common"
        indexes = [
            GinIndex(fields=["json_data"], name="%(class)s_json_idx"),
        ]
