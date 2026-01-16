"""
This module to read different (Common and Environment) properties files and to provide in single object.
"""
import os
import configparser

from collab.core.constants.core_constants import ConfConst


class Config:

    @classmethod
    def load_config(cls, config_name, config_file_path):
        if os.path.isfile(config_file_path):
            setattr(cls, config_name, configparser.RawConfigParser())
            config = getattr(cls, config_name)
            config.read(config_file_path)
        else:
            raise FileNotFoundError("File not found: " + config_file_path)


class ConfigReader(Config):

    @classmethod
    def load_config_common(cls):
        cls.load_config("common", ConfConst.COMMON_CONFIG_PATH)

    @classmethod
    def load_config_environment(cls):
        cls.load_config("environment", ConfConst.ENVIRONMENT_CONFIG_PATH)

    @classmethod
    def load_all_configs(cls):
        cls.load_config_common()
        cls.load_config_environment()
