from datetime import datetime

import pytz


class TimeZoneConvertor:
    UTC = pytz.utc
    IST = pytz.timezone("Asia/Kolkata")

    @classmethod
    def now_in_utc(cls):
        return datetime.now(cls.UTC).strftime("%Y:%m:%d %H:%M:%S %Z %z")

    @classmethod
    def now_in_utc_as_string(cls):
        return str(cls.now_in_utc())

    @classmethod
    def now_in_ist(cls):
        return datetime.now(cls.IST).strftime("%Y:%m:%d %H:%M:%S %Z %z")

    @classmethod
    def now_in_ist_as_string(cls):
        return str(cls.now_in_ist())
