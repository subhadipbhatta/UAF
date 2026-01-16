import copy


class Params:
    def __init__(self):
        self.params = {}

    def reset_params(self):
        self.params = {}
        return self

    def add_to_params(self, key, value):
        self.params[key] = value
        return self


class Data:
    def __init__(self):
        self.data = {}

    def reset_data(self):
        self.data = {}
        return self

    def add_to_data(self, key, value):
        self.data[key] = value
        return self


class JSON:
    def __init__(self):
        self.json = {}

    def reset_json(self):
        self.json = {}
        return self

    def add_to_json(self, key, value):
        self.json[key] = value
        return self


class Headers:
    def __init__(self):
        self.headers = {}

    def reset_headers(self):
        self.headers = {}
        return self

    def add_to_headers(self, key, value):
        self.headers[key] = value
        return self

    def add_to_headers_accept(self, value):
        self.headers["Accept"] = value
        return self

    def add_to_headers_no_cache_control(self):
        self.headers["cache-control"] = "no-cache"
        return self

    def add_to_headers_content_type(self, value):
        self.headers["Content-Type"] = value
        return self

    def add_to_headers_authorization_bearer_token(self, access_token):
        self.headers["Authorization"] = f"Bearer {access_token}"
        return self


class Files:
    def __init__(self):
        self.files = {}

    def reset_files(self):
        self.files = {}

    def add_tuple_to_files(self, key, value_tuple):
        self.files[key] = value_tuple


class RequestKwargs(Params, Data, JSON, Headers, Files):
    def __init__(self):
        Params.__init__(self)
        Data.__init__(self)
        JSON.__init__(self)
        Headers.__init__(self)
        Files.__init__(self)
        self._kwargs = {}

    @property
    def kwargs(self):
        if self.headers:
            self._kwargs["headers"] = copy.deepcopy(self.headers)
        if self.params:
            self._kwargs["params"] = copy.deepcopy(self.params)
        if self.data:
            self._kwargs["data"] = copy.deepcopy(self.data)
        elif self.json:
            self._kwargs["json"] = copy.deepcopy(self.json)
        elif self.files:
            self._kwargs["files"] = copy.deepcopy(self.files)
        return self._kwargs

    @kwargs.setter
    def kwargs(self, kwargs):
        self._kwargs = kwargs

    @kwargs.deleter
    def kwargs(self):
        self.__init__()

    def reset(self):
        self.__init__()
