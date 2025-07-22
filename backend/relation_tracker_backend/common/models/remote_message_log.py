"""This module defines a model for remote message logs."""
from common import models
from common.models import RemoteMessageActivity, TimestampedModel
from common.models.base import BaseModel
from django.contrib.contenttypes.fields import GenericForeignKey
from django.contrib.contenttypes.models import ContentType
from django.db.models import ForeignKey, Model, UUIDField


class RemoteMessageLog(BaseModel, TimestampedModel):
    """Model for remote message logs."""

    content_type = ForeignKey(ContentType, on_delete=models.CASCADE)
    object_id = UUIDField()
    content_object = GenericForeignKey()

    @classmethod
    def update_or_create_remote_message_repo(
        cls, *, content_object: Model, remote_message: "RemoteMessageActivity"
    ) -> "RemoteMessageLog":
        """
        Update or creates a remote message repository entry in the database.

        Locates an existing record based on the combination of `content_object` and
        `remote_message`. If found, updates the instance with new values. Otherwise,
        creates a new one with the provided data.

        Args:
            content_object (Model): The content object associated with the remote
                message.
            remote_message (RemoteMessageActivity): The remote message activity object
                to be logged.

        Returns:
            RemoteMessageLog: The updated or newly created record in the remote message
                log.
        """
        obj, _ = cls.objects.update_or_create(
            object_id=content_object.id,
            remote_message=remote_message,
            defaults={"content_object": content_object},
        )
        return obj
