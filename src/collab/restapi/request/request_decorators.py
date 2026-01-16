from functools import wraps


class Methods:
    """
    It used to decorate method to implement get,post,put,delete call.
    It expects rest_client and base_url on called object
    """

    @staticmethod
    def inner_method(method, path, path_params, func, raw_request, *args, **kwargs):
        path = Methods.process_path(path, path_params, *args)
        self_obj = args[0]
        if raw_request:
            return self_obj.rest_client.raw_request(
                method, self_obj.base_url + path, **kwargs
            )
        return self_obj.rest_client.request(method, self_obj.base_url + path, **kwargs)

    @staticmethod
    def process_path(path, path_params, *args):
        if path_params:
            args_only = list(args[1:])
            path_kwargs = {}
            for key, value in zip(path_params, args_only):
                path_kwargs[key] = value
            path = path.format(**path_kwargs)
        return path

    @staticmethod
    def get(path="", path_params=None, raw_request=False):
        def decorated_method(func):
            @wraps(func)
            def inner_decorated(*args, **kwargs):
                return Methods.inner_method(
                    "GET", path, path_params, func, raw_request, *args, **kwargs
                )

            return inner_decorated

        return decorated_method

    @staticmethod
    def post(path="", path_params=None, raw_request=False):
        def decorated_method(func):
            @wraps(func)
            def inner_decorated(*args, **kwargs):
                return Methods.inner_method(
                    "POST", path, path_params, func, raw_request, *args, **kwargs
                )

            return inner_decorated

        return decorated_method

    @staticmethod
    def put(path="", path_params=None, raw_request=False):
        def decorated_method(func):
            @wraps(func)
            def inner_decorated(*args, **kwargs):
                return Methods.inner_method(
                    "PUT", path, path_params, func, raw_request, *args, **kwargs
                )

            return inner_decorated

        return decorated_method

    @staticmethod
    def delete(path="", path_params=None, raw_request=False):
        def decorated_method(func):
            @wraps(func)
            def inner_decorated(*args, **kwargs):
                return Methods.inner_method(
                    "DELETE", path, path_params, func, raw_request, *args, **kwargs
                )

            return inner_decorated

        return decorated_method
