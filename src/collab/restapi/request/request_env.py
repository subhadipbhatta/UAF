class RequestEnv:
    def __init__(self, environment_name="default"):
        self.environment_name = environment_name
        self.env = {}

    def set(self, key, value):
        self.env[key] = value

    def get(self, key, default=None):
        return self.env.get(key, default)

    def delete(self, key):
        if key in self.env:
            self.env.pop(key)

    def reset(self):
        self.env = {}
