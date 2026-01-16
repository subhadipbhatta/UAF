import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from collab.core.utils.logger_factory import LoggerFactory
from collab.ui.exceptions.user_defined_exceptions import BrowserException
from settings import Settings

logger = LoggerFactory.get_logger()
dir_path = os.path.dirname(os.path.realpath(__file__))
remote_grid_url = Settings.COLLAB_REMOTE_GRID_URL


class Browser:

    @classmethod
    def get_driver(cls, setting={"browser": "chrome", "environment": "local",
                                  "headless": "false"}):
        if setting["environment"] == "local":
            return cls.get_local_driver_instance(setting)
        elif setting["environment"] == "remote":
            return cls.get_remote_driver_instance(setting)

    @classmethod
    def get_local_driver_instance(cls, setting):
        chrome_options = cls.set_chrome_driver_options(setting)
        if setting["browser"] == 'chrome' and "version" not in setting.keys():
            driver = webdriver.Chrome(options=chrome_options)
        elif setting["browser"] == 'chrome' and "version" in setting.keys():
            driver = webdriver.Chrome(options=chrome_options)
        else:
            logger.error("Invalid Browser passed", exc_info=True)
            raise BrowserException("Invalid Browser passed")
        return driver

    @classmethod
    def get_remote_driver_instance(cls, setting):
        # Make sure to run "docker-compose up -d" before running test
        chrome_options = cls.set_chrome_driver_options(setting)
        capabilities = {'browserName': 'chrome', 'javascriptEnabled': True}
        capabilities.update(chrome_options.to_capabilities())
        return webdriver.Remote(
            command_executor=remote_grid_url,
            desired_capabilities=capabilities)

    @staticmethod
    def set_chrome_driver_options(setting):
        chrome_options = Options()
        if setting["headless"] == "true":
            chrome_options.add_argument("--headless")
        else:
            chrome_options.add_argument("--start-maximized")
        return chrome_options
