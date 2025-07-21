from common.builders import RemoteMessageLogBuilder


class RemoteMessageService:
    def __init__(self, remote_message: "RemoteMessageActivity"):
        self.remote_message = remote_message

    def upload_remote_message(self, instances) -> None:
        remote_message_log = RemoteMessageLogBuilder.build(
            instances=instances, remote_message=self.remote_message
        )
        RemoteMessageLogRepository().bulk_create(remote_message_log)
