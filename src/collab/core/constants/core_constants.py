"""
Module to contain all constants of collab
"""
from settings import Settings


class ConfConst:
    COMMON_CONFIG_PATH = Settings.COMMON_CONFIG_PATH
    ENVIRONMENT_CONFIG_PATH = Settings.ENVIRONMENT_CONFIG_PATH


class LogConst:
    DEFAULT_LOGGER_NAME = "COLLAB"
    LOGGER_CONFIG_PATH = Settings.LOGGER_CONFIG_PATH
