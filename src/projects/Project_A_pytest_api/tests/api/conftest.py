import pytest


# from projects.Project_A_pytest_api.tests.api.fixtures.reportportal_fixtures import logger


# To use collab logger, uncomment below one and comment out above one
from collab.core.utils.logger_factory import LoggerFactory
from collab.restapi.request.request_env import RequestEnv
from collab.restapi.request.request_kwargs import RequestKwargs
from collab.restapi.response.response_history import History
from collab.core.utils.config_reader import ConfigReader

from projects.Project_AA_pytest_ui_api.path_objects.client import Client


# To use collab logger, uncomment below one fixture
@pytest.fixture(scope="session")
def logger():
    logger = LoggerFactory.get_logger("TEST")
    yield logger


@pytest.fixture(scope="session")
def config():
    ConfigReader.load_all_configs()
    yield ConfigReader


@pytest.fixture(scope="session")
def history():
    yield History


@pytest.fixture(scope="session")
def env():
    yield RequestEnv()


@pytest.fixture(scope="session")
def req_kwargs():
    yield RequestKwargs()


@pytest.fixture()
def client(logger, config, history, env, req_kwargs):
    client = Client(logger, config, history, env, req_kwargs)
    yield client
    del client
