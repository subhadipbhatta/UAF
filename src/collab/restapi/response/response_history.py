from collab.core.utils.datetime_handler import TimeZoneConvertor
from collab.core.utils.logger_factory import LoggerFactory

logger = LoggerFactory.get_logger()


class History:
    HISTORY_STACK = []

    @classmethod
    def push(cls, value):
        cls.HISTORY_STACK.append(value)

    @classmethod
    def format_and_push(cls, method, url, kwargs, res):
        value = HistoryItemFormat(method, url, kwargs, res).history_item
        cls.HISTORY_STACK.append(value)

    @classmethod
    def get(cls, index=-1):
        if len(cls.HISTORY_STACK) > index >= 0:
            return cls.HISTORY_STACK[index]

    @classmethod
    def print_history(cls):
        for item in cls.HISTORY_STACK:
            logger.info(str(item))

    @classmethod
    def save_to_file(cls, output_file):
        with open(output_file, "w") as fl:
            for item in cls.HISTORY_STACK:
                fl.write(str(item))


class HistoryItemFormat:
    def __init__(self, method, url, kwargs, res):
        self.method = method
        self.url = url
        self.kwargs = kwargs
        self.res = res
        self.request = None
        self.response = None
        self.history_item = dict()
        self.build()

    def reset(self):
        self.request = None
        self.response = None
        self.history_item = dict()

    def build(self):
        self.request = {
            "time": TimeZoneConvertor.now_in_utc_as_string(),
            "method": self.method,
            "url": self.url,
            "kwargs": self.kwargs,
        }
        if self.res:
            self.response = {
                "time": TimeZoneConvertor.now_in_utc_as_string(),
                "url": self.res.url,
                "status_code": self.res.status_code,
                "text": self.res.text,
                "header": self.res.headers,
            }
        else:
            self.response = {
                "time": TimeZoneConvertor.now_in_utc_as_string(),
                "url": None,
                "status_code": None,
                "text": None,
                "header": None,
            }
        self.history_item = dict()
        self.history_item["request"] = self.request
        self.history_item["response"] = self.response
