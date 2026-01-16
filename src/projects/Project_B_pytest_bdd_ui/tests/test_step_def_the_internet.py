import pytest
import time

from pytest_bdd import scenarios, given, when, then, parsers
from collab.core.utils.logger_factory import LoggerFactory
from projects.Project_B_pytest_bdd_ui.pageobjects.actions.HomePage import HomePage
from projects.Project_B_pytest_bdd_ui.pageobjects.verifications.HomePageVerification import HomePageVerification


logger = LoggerFactory.get_logger("TEST")

# Scenarios
scenarios('../features/the_internet.feature')


class PageObjects:
    """
    Class to create single object of application to access all the pages and supported functions
    """

    def __init__(self, driver, prop):
        self.properties = prop
        self.driver = driver
        self.home = HomePage(driver)
        self.home_verify = HomePageVerification(driver)
        self.base_url = self.properties.environment.get("urls", "test.baseURI3.theinternet.home")


# Fixtures
@pytest.fixture
def app(driver, prop):
    """
    Fixture to returns the app object containing all page objects of the application
    Args:
        driver: webdriver instance
        prop: properties instance

    Returns: app object containing all the page objects

    """
    pages = PageObjects(driver, prop)
    logger.info("-- Test Started --")
    yield pages
    del pages
    logger.info("-- Test Ended --")


# Given Steps

@given('Load the Home page')
def timesheet_home(app):
    app.home.open_url(app.base_url)


# When Steps
@when(parsers.parse('wait for "{time_to_wait}" seconds'))
def login(time_to_wait):
    time.sleep(int(time_to_wait))


# Then Steps
@then(parsers.parse('Page title should be "{page_title}"'))
def user_logged_in(app, page_title):
    assert app.home.get_title() == page_title
