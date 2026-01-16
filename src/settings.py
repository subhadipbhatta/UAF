import os
from dotenv import load_dotenv
from pathlib import Path

from collab.core.settings.base_settings import BaseSettings

dotenv_path = Path('.env')
if "ENV" in os.environ:
    print("[WARN] .env file not found")
else:
    print("[INFO] Got the .env file")

load_dotenv(dotenv_path=dotenv_path)


class Paths:
    ABS_PATH = os.path.abspath(__file__)
    BASE_DIR = os.path.dirname(ABS_PATH)
    FRAMEWORK_DIR_PATH = os.path.join(BASE_DIR, "collab")
    CONFIGURATION_DIR_PATH = os.path.join(BASE_DIR, "configuration")
    REPORTS_DIR_PATH = os.path.join(BASE_DIR, "reports")


DEFAULT_ENV_CONFIG = {
    "ENV": "qa",
    "COLLAB_REMOTE_GRID_URL": "http://localhost:4444/wd/hub",
    "COMMON_CONFIG_PATH": os.path.join(os.getcwd(), "configuration", "common", "config.ini"),
    "ENVIRONMENT_CONFIG_PATH": os.path.join(os.getcwd(), "configuration", "environments", os.getenv("ENV", "qa") + ".ini"),
    "LOGGER_CONFIG_PATH": os.path.join(os.getcwd(), "configuration", "common", "logger.ini"),
    "APP_PWD": "my_secret_sauce",
    "BROWSER": "chrome"
}


class Settings(BaseSettings, Paths):
    initialized = False

    @classmethod
    def initialize(cls):
        if not cls.initialized:
            cls.set_default_env_variables(**DEFAULT_ENV_CONFIG)
            cls.setup_settings()
            print("[Info] Settings initialized: ")
            print(dir(Settings))


Settings.initialize()
