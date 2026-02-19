from .pet import Pet
from .helpers.pet_helper import PetHelper


class Client:
    def __init__(self, logger, config, history, env, req_kwargs):
        self.logger = logger
        self.config = config
        self.history = history
        self.env = env
        self.req_kwargs = req_kwargs

        self.pet = Pet(self)
        self.pet_helper = PetHelper(self)
