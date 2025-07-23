"""
Repository class for interacting with `RemoteMessageLog` entities.

This class provides methods for managing and querying `RemoteMessageLog`
objects in the data store. It inherits from `BaseRepository` and
specializes its functionality for the `RemoteMessageLog` model.
"""
from common.logger import BaseLogger
from common.models.remote_message_log import RemoteMessageLog
from common.repositories import BaseRepository


class RemoteMessageLogRepository(BaseRepository):
    """
    Repository class for interacting with `RemoteMessageLog` entities.

    This class provides methods for managing and querying `RemoteMessageLog`
    objects in the data store. It inherits from `BaseRepository` and
    specializes its functionality for the `RemoteMessageLog` model.

    Methods:
        None

    Attributes:
        None
    """

    def __init__(self):
        """
        Initialize an instance of a class inheriting from `RemoteMessageLog`.

        Attributes:
            None
        """
        super().__init__(RemoteMessageLog)
        self.logger = BaseLogger(instance=self)
