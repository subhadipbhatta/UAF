"""
This module logger Factory class to configure and get logger as per ini file.
"""
import logging
import logging.config

from collab.core.constants.core_constants import LogConst


class LoggerFactory:

    LOGGER_CONFIG_PATH = LogConst.LOGGER_CONFIG_PATH
    DEFAULT_LOGGER_NAME = LogConst.DEFAULT_LOGGER_NAME

    @classmethod
    def get_logger(cls, logger_name=DEFAULT_LOGGER_NAME, config_file_path=LOGGER_CONFIG_PATH):
        logging.config.fileConfig(fname=config_file_path)
        return logging.getLogger(logger_name)
