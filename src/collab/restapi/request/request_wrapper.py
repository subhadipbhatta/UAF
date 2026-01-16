"""
A wrapper around Requests to make RestFul API Calls
"""
import requests
from requests.exceptions import RequestException
from collab.restapi.response.response_history import History
from collab.restapi.response.response_validator import ResponseValidator
from collab.core.utils.logger_factory import LoggerFactory

logger = LoggerFactory.get_logger()


class RequestWrapper:
    requests = requests

    @classmethod
    def raw_request(cls, method, url, **kwargs):
        res = None
        try:
            logger.debug(f"Method: {method}, url: {url}, kwargs: {kwargs}")
            res = cls.requests.request(method=method, url=url, **kwargs)
            logger.debug(f"Status Code: {res.status_code}, Got response: {res.text}")
        except RequestException as e:
            logger.error("An error occurred:")
            logger.error(e)
        finally:
            History.format_and_push(method, url, kwargs, res)
            return res

    @classmethod
    def request(cls, method, url, **kwargs):
        return ResponseValidator(cls.raw_request(method, url, **kwargs))

    @classmethod
    def get(cls, url, **kwargs):
        return cls.request("GET", url, **kwargs)

    @classmethod
    def delete(cls, url, **kwargs):
        return cls.request("DELETE", url, **kwargs)

    @classmethod
    def put(cls, url, **kwargs):
        return cls.request("PUT", url, **kwargs)

    @classmethod
    def patch(cls, url, **kwargs):
        return cls.request("PATCH", url, **kwargs)

    @classmethod
    def post(cls, url, **kwargs):
        return cls.request("POST", url, **kwargs)
