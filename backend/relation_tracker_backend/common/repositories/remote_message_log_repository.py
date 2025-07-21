from common.repositories import BaseRepository


class RemoteMessageLogRepository(BaseRepository):
    def __init__(self):
        super().__init__(RemoteMessageLog)
