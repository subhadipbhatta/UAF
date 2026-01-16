import time

from behave import *

from collab.core.utils.logger_factory import LoggerFactory


logger = LoggerFactory.get_logger("TEST")


@given('Load the Home page')
def step_impl(context):
    # context.browser.get('http://localhost:8000/index')
    context.pages.home.open_url(context.pages.base_url)
    print("first step")


@when('wait for "{5}" seconds')
def step_impl(context, time_to_wait):
    time.sleep(int(time_to_wait))
    print("Second Step - " + str(time_to_wait))


@then('Page title should be "{page_title}"')
def step_impl(context, page_title):
    assert context.pages.home.get_title() == page_title
    print("third step - " + page_title)
    assert True
