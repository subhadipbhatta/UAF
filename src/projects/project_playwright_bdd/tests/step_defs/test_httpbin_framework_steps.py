"""
HTTPBin Integration Step Definitions
Uses Page Objects and API Objects following framework patterns.
"""
import pytest
import time
import re
from pytest_bdd import scenarios, given, when, then, parsers

from collab.core.utils.logger_factory import LoggerFactory
from projects.project_playwright_bdd.pageobjects.pw_actions.HTTPBinFormsPage import HTTPBinFormsPage
from projects.project_playwright_bdd.pageobjects.pw_verifications.HTTPBinFormsPageVerification import HTTPBinFormsPageVerification
from projects.project_playwright_bdd.api_objects.httpbin_api import HTTPBinAPI

# Load all scenarios from the feature file
scenarios('../features/httpbin_integration.feature')

logger = LoggerFactory.get_logger("BDD_HTTPBIN")

HTTPBIN_URL = "https://httpbin.org"


# ===================================================================
# FIXTURES
# ===================================================================

@pytest.fixture
def httpbin_forms_page(page):
    """HTTPBin Forms Page Object."""
    return HTTPBinFormsPage(page)


@pytest.fixture
def httpbin_forms_verification(page):
    """HTTPBin Forms Page Verification Object."""
    return HTTPBinFormsPageVerification(page)


@pytest.fixture
def httpbin_api(playwright_api_client):
    """HTTPBin API Object."""
    return HTTPBinAPI(playwright_api_client)


# ===================================================================
# GIVEN Steps
# ===================================================================

@given('the HTTPBin application is initialized')
def httpbin_initialized(httpbin_api, logger):
    """Initialize HTTPBin application."""
    logger.info(f"HTTPBin initialized - Base URL: {HTTPBIN_URL}")
    return True


@given('I am on the HTTPBin forms page')
def on_forms_page(page, httpbin_forms_page, logger):
    """Navigate to HTTPBin forms page."""
    url = f"{HTTPBIN_URL}/forms/post"
    logger.info(f"Navigating to: {url}")
    page.goto(url)
    page.wait_for_load_state("networkidle")


# ===================================================================
# WHEN Steps - UI Actions
# ===================================================================

@when(parsers.parse('I fill the pizza order form:\n{table}'))
def fill_pizza_form_table(httpbin_forms_page, table, test_data, logger):
    """Fill pizza order form from table data."""
    # Parse table data
    lines = [line.strip() for line in table.strip().split('\n') if line.strip() and '|' in line]
    form_data = {}
    
    for line in lines:
        parts = [p.strip() for p in line.split('|') if p.strip()]
        if len(parts) == 2 and parts[0] not in ['field', 'Field']:
            form_data[parts[0]] = parts[1]
    
    logger.info(f"Form data: {form_data}")
    
    # Fill customer name
    if 'customer' in form_data:
        httpbin_forms_page.input_customer_name(form_data['customer'])
        test_data['form_customer'] = form_data['customer']
    
    # Select size
    if 'size' in form_data:
        httpbin_forms_page.select_size(form_data['size'])
        test_data['form_size'] = form_data['size']
    
    # Check toppings
    if 'toppings' in form_data:
        toppings = [t.strip() for t in form_data['toppings'].split(',')]
        for topping in toppings:
            httpbin_forms_page.check_topping(topping)
        test_data['form_toppings'] = toppings


@when('I submit the order')
def submit_order(httpbin_forms_page, test_data, logger):
    """Submit the pizza order form."""
    logger.info("Submitting order")
    httpbin_forms_page.submit_order_with_navigation()
    test_data['form_submitted'] = True


@when('I navigate to HTTPBin homepage')
def navigate_homepage(page, logger):
    """Navigate to HTTPBin homepage."""
    logger.info(f"Navigating to: {HTTPBIN_URL}")
    page.goto(HTTPBIN_URL)
    page.wait_for_load_state("networkidle")


# ===================================================================
# WHEN Steps - API Actions
# ===================================================================

@when('I send a GET request via HTTPBin API')
def send_get_request(httpbin_api, test_data, logger):
    """Send GET request via API."""
    logger.info("Sending GET request")
    response = httpbin_api.get()
    test_data['api_response'] = response
    test_data['api_status'] = httpbin_api.get_last_status()


@when(parsers.parse('I send a POST request with JSON data:\n{table}'))
def send_post_with_json(httpbin_api, table, test_data, logger):
    """Send POST request with JSON data from table."""
    lines = [line.strip() for line in table.strip().split('\n') if line.strip() and '|' in line]
    json_data = {}
    
    for line in lines:
        parts = [p.strip() for p in line.split('|') if p.strip()]
        if len(parts) == 2:
            json_data[parts[0]] = parts[1]
    
    logger.info(f"POST JSON data: {json_data}")
    response = httpbin_api.post(json_data=json_data)
    test_data['api_response'] = response
    test_data['api_status'] = httpbin_api.get_last_status()
    test_data['posted_data'] = json_data


@when(parsers.parse('I send a PUT request with JSON data:\n{table}'))
def send_put_with_json(httpbin_api, table, test_data, logger):
    """Send PUT request with JSON data from table."""
    lines = [line.strip() for line in table.strip().split('\n') if line.strip() and '|' in line]
    json_data = {}
    
    for line in lines:
        parts = [p.strip() for p in line.split('|') if p.strip()]
        if len(parts) == 2:
            json_data[parts[0]] = parts[1]
    
    logger.info(f"PUT JSON data: {json_data}")
    response = httpbin_api.put(json_data=json_data)
    test_data['api_response'] = response
    test_data['api_status'] = httpbin_api.get_last_status()
    test_data['posted_data'] = json_data


@when('I send a DELETE request via HTTPBin API')
def send_delete_request(httpbin_api, test_data, logger):
    """Send DELETE request via API."""
    logger.info("Sending DELETE request")
    response = httpbin_api.delete()
    test_data['api_response'] = response
    test_data['api_status'] = httpbin_api.get_last_status()


@when(parsers.parse('I send a GET request with query params:\n{table}'))
def send_get_with_params(httpbin_api, table, test_data, logger):
    """Send GET request with query parameters from table."""
    lines = [line.strip() for line in table.strip().split('\n') if line.strip() and '|' in line]
    params = {}
    
    for line in lines:
        parts = [p.strip() for p in line.split('|') if p.strip()]
        if len(parts) == 2:
            params[parts[0]] = parts[1]
    
    logger.info(f"GET params: {params}")
    response = httpbin_api.get(params=params)
    test_data['api_response'] = response
    test_data['api_status'] = httpbin_api.get_last_status()
    test_data['query_params'] = params


@when('I fetch a UUID from HTTPBin API')
def fetch_uuid(httpbin_api, test_data, logger):
    """Fetch UUID from API."""
    logger.info("Fetching UUID")
    response = httpbin_api.get_uuid()
    test_data['api_response'] = response
    test_data['api_status'] = httpbin_api.get_last_status()
    
    if httpbin_api.get_last_status() == 200:
        data = httpbin_api.get_last_response_json()
        test_data['uuid'] = data.get('uuid')
        logger.info(f"UUID: {test_data['uuid']}")


@when('I request HTML content from HTTPBin API')
def request_html(httpbin_api, test_data, logger):
    """Request HTML content from API."""
    logger.info("Requesting HTML")
    response = httpbin_api.get_html()
    test_data['api_response'] = response
    test_data['api_status'] = httpbin_api.get_last_status()
    test_data['content_type'] = httpbin_api.get_last_response_headers().get('content-type', '')
    test_data['html_content'] = httpbin_api.get_last_response_text()


@when(parsers.parse('I set a cookie "{name}" with value "{value}" via API'))
def set_cookie(httpbin_api, name, value, test_data, logger):
    """Set cookie via API."""
    logger.info(f"Setting cookie: {name}={value}")
    response = httpbin_api.set_cookie(name, value)
    test_data['api_response'] = response
    test_data['api_status'] = httpbin_api.get_last_status()
    test_data['cookie_name'] = name
    test_data['cookie_value'] = value


@when('I get all cookies via API')
def get_cookies(httpbin_api, test_data, logger):
    """Get all cookies via API."""
    logger.info("Getting cookies")
    response = httpbin_api.get_cookies()
    test_data['cookies_response'] = response
    
    if httpbin_api.get_last_status() == 200:
        data = httpbin_api.get_last_response_json()
        test_data['cookies'] = data.get('cookies', {})
        logger.info(f"Cookies: {test_data['cookies']}")


@when('I request a PNG image from HTTPBin API')
def request_png(httpbin_api, test_data, logger):
    """Request PNG image from API."""
    logger.info("Requesting PNG image")
    response = httpbin_api.get_image("png")
    test_data['api_response'] = response
    test_data['api_status'] = httpbin_api.get_last_status()
    test_data['content_type'] = httpbin_api.get_last_response_headers().get('content-type', '')


@when(parsers.parse('I decode base64 string "{encoded}" via API'))
def decode_base64(httpbin_api, encoded, test_data, logger):
    """Decode base64 string via API."""
    logger.info(f"Decoding base64: {encoded}")
    response = httpbin_api.decode_base64(encoded)
    test_data['api_response'] = response
    test_data['api_status'] = httpbin_api.get_last_status()
    test_data['decoded_text'] = httpbin_api.get_last_response_text().strip()


@when(parsers.parse('I request {num:d} redirects via HTTPBin API'))
def request_redirects(httpbin_api, num, test_data, logger):
    """Request redirects via API."""
    logger.info(f"Requesting {num} redirects")
    response = httpbin_api.get_redirect(num)
    test_data['api_response'] = response
    test_data['api_status'] = httpbin_api.get_last_status()
    test_data['final_url'] = response.response.url


@when(parsers.parse('I request a {delay:d} second delayed response via API'))
def request_delayed(httpbin_api, delay, test_data, logger):
    """Request delayed response via API."""
    logger.info(f"Requesting {delay} second delayed response")
    start_time = time.time()
    response = httpbin_api.get_delayed_response(delay)
    elapsed = time.time() - start_time
    
    test_data['api_response'] = response
    test_data['api_status'] = httpbin_api.get_last_status()
    test_data['elapsed_time'] = elapsed
    test_data['expected_delay'] = delay
    logger.info(f"Response received in {elapsed:.2f} seconds")


@when(parsers.parse('I request status code {code:d} via API'))
def request_status_code(httpbin_api, code, test_data, logger):
    """Request specific status code via API."""
    logger.info(f"Requesting status code {code}")
    response = httpbin_api.get_status(code)
    test_data['api_response'] = response
    test_data['api_status'] = httpbin_api.get_last_status()


@when('I fetch user agent from HTTPBin API')
def fetch_user_agent(httpbin_api, test_data, logger):
    """Fetch user agent from API."""
    logger.info("Fetching user agent")
    response = httpbin_api.get_user_agent()
    test_data['api_response'] = response
    test_data['api_status'] = httpbin_api.get_last_status()
    
    if httpbin_api.get_last_status() == 200:
        data = httpbin_api.get_last_response_json()
        test_data['user_agent'] = data.get('user-agent', '')
        logger.info(f"User Agent: {test_data['user_agent']}")


# ===================================================================
# THEN Steps - UI Verifications
# ===================================================================

@then('I should see the form submission response')
def verify_form_response(page, logger):
    """Verify form response is displayed."""
    content = page.content()
    logger.info("Verifying form response")
    assert content, "Page content should not be empty"


@then(parsers.parse('the response should contain customer name "{name}"'))
def verify_customer_in_response(page, name, logger):
    """Verify customer name in response."""
    content = page.content()
    logger.info(f"Verifying customer name '{name}' in response")
    assert name in content, f"Customer name '{name}' should be in response"


@then('the page should be accessible')
def verify_page_accessible(page, logger):
    """Verify page is accessible."""
    title = page.title()
    logger.info(f"Page title: {title}")
    assert 'httpbin' in title.lower(), f"Page should be httpbin, got title: {title}"


@then('the form should be loaded')
def verify_form_loaded(httpbin_forms_verification, logger):
    """Verify form is loaded."""
    logger.info("Verifying form is loaded")
    assert httpbin_forms_verification.verify_form_loaded(), "Form should be loaded"


@then('the customer name field should be visible')
def verify_customer_field(httpbin_forms_verification, logger):
    """Verify customer name field is visible."""
    logger.info("Verifying customer name field")
    assert httpbin_forms_verification.is_present_customer_name_field(), "Customer name field should be visible"


@then('the submit button should be visible')
def verify_submit_button(httpbin_forms_verification, logger):
    """Verify submit button is visible."""
    logger.info("Verifying submit button")
    assert httpbin_forms_verification.is_present_submit_button(), "Submit button should be visible"


# ===================================================================
# THEN Steps - API Verifications
# ===================================================================

@then(parsers.parse('the API response status should be {status:d}'))
def verify_api_status(test_data, status, logger):
    """Verify API response status."""
    actual = test_data.get('api_status')
    logger.info(f"Expected status: {status}, Actual: {actual}")
    assert actual == status, f"Expected {status}, got {actual}"


@then(parsers.parse('the final response status should be {status:d}'))
def verify_final_status(test_data, status, logger):
    """Verify final response status (after redirects)."""
    actual = test_data.get('api_status')
    logger.info(f"Expected final status: {status}, Actual: {actual}")
    assert actual == status, f"Expected {status}, got {actual}"


@then('the response should contain request headers')
def verify_headers_in_response(test_data, logger):
    """Verify response contains request headers."""
    response = test_data.get('api_response')
    data = response.get_json()
    headers = data.get('headers', {})
    logger.info(f"Headers: {headers}")
    assert headers, "Response should contain headers"


@then('the response should echo the posted JSON data')
def verify_posted_json(test_data, logger):
    """Verify response echoes posted JSON."""
    response = test_data.get('api_response')
    data = response.get_json()
    posted = test_data.get('posted_data', {})
    echoed = data.get('json', {})
    logger.info(f"Posted: {posted}, Echoed: {echoed}")
    assert echoed == posted, f"Posted data should be echoed"


@then('the response should echo the updated data')
def verify_updated_json(test_data, logger):
    """Verify response echoes updated JSON."""
    response = test_data.get('api_response')
    data = response.get_json()
    posted = test_data.get('posted_data', {})
    echoed = data.get('json', {})
    logger.info(f"Updated: {posted}, Echoed: {echoed}")
    assert echoed == posted, f"Updated data should be echoed"


@then(parsers.parse('the response should contain query args "{arg1}" and "{arg2}"'))
def verify_query_args(test_data, arg1, arg2, logger):
    """Verify query args in response."""
    response = test_data.get('api_response')
    data = response.get_json()
    args = data.get('args', {})
    logger.info(f"Query args: {args}")
    assert arg1 in args, f"Arg '{arg1}' should be in response"
    assert arg2 in args, f"Arg '{arg2}' should be in response"


@then('the UUID should be a valid format')
def verify_uuid_format(test_data, logger):
    """Verify UUID is valid format."""
    uuid = test_data.get('uuid', '')
    logger.info(f"UUID: {uuid}")
    # UUID format: 8-4-4-4-12 hex chars
    pattern = r'^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$'
    assert re.match(pattern, uuid.lower()), f"UUID should match format, got: {uuid}"


@then(parsers.parse('the content type should be "{expected}"'))
def verify_content_type(test_data, expected, logger):
    """Verify content type."""
    actual = test_data.get('content_type', '')
    logger.info(f"Content-Type: {actual}")
    assert expected in actual, f"Content-Type should contain '{expected}', got '{actual}'"


@then('the response should contain valid HTML')
def verify_valid_html(test_data, logger):
    """Verify response is valid HTML."""
    html = test_data.get('html_content', '')
    logger.info(f"HTML length: {len(html)}")
    assert '<html' in html.lower() or '<!doctype' in html.lower(), "Should have HTML tags"


@then(parsers.parse('the cookies should contain "{name}" with value "{value}"'))
def verify_cookie_value(test_data, name, value, logger):
    """Verify cookie value."""
    cookies = test_data.get('cookies', {})
    logger.info(f"Cookies: {cookies}")
    assert name in cookies, f"Cookie '{name}' should exist"
    assert cookies[name] == value, f"Cookie '{name}' should be '{value}'"


@then(parsers.parse('the decoded text should be "{expected}"'))
def verify_decoded_text(test_data, expected, logger):
    """Verify decoded text."""
    actual = test_data.get('decoded_text', '')
    logger.info(f"Decoded: '{actual}', Expected: '{expected}'")
    assert actual == expected, f"Decoded text should be '{expected}', got '{actual}'"


@then(parsers.parse('the final URL should contain "{expected}"'))
def verify_final_url(test_data, expected, logger):
    """Verify final URL after redirects."""
    url = test_data.get('final_url', '')
    logger.info(f"Final URL: {url}")
    assert expected in url, f"Final URL should contain '{expected}', got '{url}'"


@then(parsers.parse('the response time should be at least {seconds:d} seconds'))
def verify_response_time(test_data, seconds, logger):
    """Verify response time."""
    elapsed = test_data.get('elapsed_time', 0)
    logger.info(f"Elapsed: {elapsed:.2f}s, Expected: >= {seconds}s")
    assert elapsed >= seconds - 0.5, f"Response should take at least {seconds}s"


@then('the user agent should not be empty')
def verify_user_agent_not_empty(test_data, logger):
    """Verify user agent is not empty."""
    user_agent = test_data.get('user_agent', '')
    logger.info(f"User Agent: {user_agent}")
    assert user_agent, "User agent should not be empty"
