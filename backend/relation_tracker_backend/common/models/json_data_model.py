"""This module defines an abstract base class for models that include JSON data fields."""
from django.contrib.postgres.indexes import GinIndex
from django.core.serializers.json import DjangoJSONEncoder
from django.db import models
from django.db.models import JSONField
from django.utils.translation import gettext_lazy as _


class JSONDataModel(models.Model):
    """Abstract base class for models that include JSON data fields."""

    json_data = JSONField(
        blank=True,
        null=True,
        default=dict,
        encoder=DjangoJSONEncoder,
        help_text=_("JSON data field."),
    )
    private_json_data = JSONField(
        blank=True,
        null=True,
        default=dict,
        encoder=DjangoJSONEncoder,
        help_text=_("Private JSON data field."),
    )

    class Meta:
        indexes: list["GinIndex"] = [
            GinIndex(fields=["json_data"], name="%(class)s_json_idx"),
            GinIndex(fields=["private_json_data"], name="%(class)s_pri_idx"),
        ]
        abstract: bool = True
