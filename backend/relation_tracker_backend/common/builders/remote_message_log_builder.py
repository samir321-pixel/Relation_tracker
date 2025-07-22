"""This module provides a class for building RemoteMessageLogs from model instances."""
import typing
from typing import Any, List

from common.models.remote_message_log import RemoteMessageLog

if typing.TYPE_CHECKING:
    from common.models import RemoteMessageActivity


class RemoteMessageLogBuilder:
    """A class for building RemoteMessageLogs from model instances."""

    @staticmethod
    def build(
        instances: List[Any], remote_message: "RemoteMessageActivity" = None
    ) -> List[RemoteMessageLog]:
        """Build a list of RemoteMessageLogs from a list of model instances and optionally a RemoteMessageActivity.

        Args:
            instances (List[Any]): A list of model instances that will be associated to the RemoteMessageLog
            remote_message (RemoteMessageActivity, optional): The RemoteMessageActivity associated to the RemoteMessageLogs. Defaults to None.

        Returns:
            List[RemoteMessageLog]: A list of RemoteMessageLogs.
        """
        return [
            RemoteMessageLog(remote_message=remote_message, content_object=instance)
            for instance in instances
        ]
