from .helpers.users_helper import UsersHelper
from .users import Users


class Client:
    def __init__(self, logger, config, history, env, req_kwargs):
        self.logger = logger
        self.config = config
        self.history = history
        self.env = env
        self.req_kwargs = req_kwargs

        self.users = Users(self)
        self.users_helper = UsersHelper(self)
