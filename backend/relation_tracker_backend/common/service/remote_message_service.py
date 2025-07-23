"""
Provide operations for creating and uploading remote message logs.

This module defines a service class responsible for handling tasks related
to remote message logging, including building logs based on provided
instances and storing them using repositories.
"""
import typing

from common.builders import RemoteMessageLogBuilder
from common.repositories.remote_message_log_repository import RemoteMessageLogRepository

if typing.TYPE_CHECKING:
    from common.models import RemoteMessageActivity


class RemoteMessageService:
    """
    Handle the operations related to remote message services.

    This class is responsible for managing and executing operations for
    remote messages, including building logs and interacting with repositories
    to upload remote messages.

    Attributes:
        remote_message: An instance of RemoteMessageActivity representing the
                        remote message to be processed.
    """

    def __init__(self, remote_message: "RemoteMessageActivity"):
        """
        Initialize a new instance of the respective class.

        Attributes:
            remote_message (RemoteMessageActivity): Represents the remote message
                activity associated with this instance.
        """
        self.remote_message = remote_message

    def upload_remote_message(self, instances: list) -> None:
        """
        Upload a remote message log for given instances.

        This method builds a remote message log using the provided instances and the
        remote message object. Then, it stores the built log in bulk.

        Args:
            instances: List of instances used to create remote message logs.

        Returns:
            None
        """
        remote_message_log = RemoteMessageLogBuilder.build(
            instances=instances, remote_message=self.remote_message
        )
        RemoteMessageLogRepository().bulk_create(remote_message_log)
