from collab.restapi.request.request_wrapper import RequestWrapper
from collab.core.utils.logger_factory import LoggerFactory

logger = LoggerFactory.get_logger()


class BasePath:
    def __init__(self, client):
        self.rest_client = RequestWrapper()

        self.client = client
        if hasattr(client, "logger"):
            self.logger = client.logger
        else:
            logger.warn("Unable to find logger object on passed client")

        if hasattr(client, "config"):
            self.config = client.config
            self.base_url = self.config.environment.get("urls", "base_url")
        else:
            logger.error("Unable to find config object on passed client, Unable to set base_url")

        if hasattr(client, "env"):
            self.env = client.env
        else:
            logger.warn("Unable to find env object on passed client")

        if hasattr(client, "history"):
            self.history = client.history
        else:
            logger.warn("Unable to find history object on passed client")

        if hasattr(client, "req_kwargs"):
            self.req_kwargs = client.req_kwargs
        else:
            logger.warn("Unable to find req_kwargs object on passed client")

        self.base_url = self.config.environment.get("urls", "base_url")
