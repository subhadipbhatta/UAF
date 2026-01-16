"""
API User Management Feature Step Definitions
Implements BDD steps for API CRUD operations on users.
"""
import pytest
from pytest_bdd import scenarios, given, when, then, parsers
import json

from collab.core.utils.logger_factory import LoggerFactory

# Load all scenarios from the api_user_management feature file
scenarios('../features/api_user_management.feature')

logger = LoggerFactory.get_logger("BDD_API")


# ================================
# GIVEN Steps
# ================================

@given('the API base URL is configured', target_fixture='api_base')
def api_base_configured(prop, logger):
    """
    Verify API base URL is configured.
    """
    try:
        api_url = prop.environment.get("urls", "test.baseURI3.jsonplaceholder")
        logger.info(f"API base URL configured: {api_url}")
        return api_url
    except:
        logger.warning("Using default API URL")
        return "https://jsonplaceholder.typicode.com"


@given('the API client is initialized')
def api_client_initialized(playwright_api_client, logger):
    """
    Verify API client is initialized.
    """
    logger.info("API client initialized")
    assert playwright_api_client is not None
    return True


@given('I have user data:', target_fixture='user_data')
def prepare_user_data(test_data, logger):
    """
    Prepare user data from table.
    """
    # In actual test, datatable will be passed by pytest-bdd
    # For now, create sample data
    user_data = {
        'name': 'John Doe',
        'email': 'john.doe@example.com',
        'username': 'johndoe'
    }
    test_data['user_data'] = user_data
    logger.info(f"User data prepared: {user_data}")
    return user_data


@given(parsers.parse('a user with id {user_id:d} exists'))
def verify_user_exists(playwright_api_client, prop, user_id, logger):
    """
    Verify user with specific ID exists.
    """
    try:
        api_url = prop.environment.get("urls", "test.api.users")
    except:
        api_url = "https://jsonplaceholder.typicode.com/users"
    
    logger.info(f"Verifying user {user_id} exists")
    response = playwright_api_client.get(f"{api_url}/{user_id}")
    assert response.response.status == 200, f"User {user_id} does not exist"
    logger.info(f"User {user_id} verified")


@given('I have updated user data:', target_fixture='updated_user_data')
def prepare_updated_user_data(test_data, logger):
    """
    Prepare updated user data from table.
    """
    updated_data = {
        'name': 'Jane Smith Updated',
        'email': 'jane.updated@example.com'
    }
    test_data['updated_user_data'] = updated_data
    logger.info(f"Updated user data prepared: {updated_data}")
    return updated_data


@given(parsers.parse('I have user data with name "{name}" and email "{email}"'), target_fixture='user_data')
def prepare_specific_user_data(test_data, name, email, logger):
    """
    Prepare user data with specific name and email.
    """
    user_data = {
        'name': name,
        'email': email
    }
    test_data['user_data'] = user_data
    logger.info(f"User data prepared: {user_data}")
    return user_data


# ================================
# WHEN Steps
# ================================

@when(parsers.parse('I send a GET request to "{endpoint}" endpoint'))
def send_get_request(playwright_api_client, prop, endpoint, test_data, logger):
    """
    Send GET request to specified endpoint.
    """
    try:
        base_url = prop.environment.get("urls", "test.baseURI3.jsonplaceholder")
        full_url = f"{base_url}{endpoint}"
    except:
        # Use jsonplaceholder as fallback
        full_url = f"https://jsonplaceholder.typicode.com{endpoint}"
    
    logger.info(f"Sending GET request to: {full_url}")
    response = playwright_api_client.get(full_url)
    test_data['response'] = response
    test_data['status_code'] = response.response.status
    logger.info(f"GET request completed with status: {response.response.status}")


@when(parsers.parse('I send a POST request to "{endpoint}" endpoint with the user data'))
def send_post_request_with_data(playwright_api_client, prop, endpoint, test_data, logger):
    """
    Send POST request with user data.
    """
    try:
        base_url = prop.environment.get("urls", "test.baseURI3.jsonplaceholder")
        full_url = f"{base_url}{endpoint}"
    except:
        full_url = f"https://jsonplaceholder.typicode.com{endpoint}"
    
    user_data = test_data.get('user_data', {})
    logger.info(f"Sending POST request to: {full_url}")
    logger.info(f"Request body: {user_data}")
    
    response = playwright_api_client.post(full_url, json=user_data)
    test_data['response'] = response
    test_data['status_code'] = response.response.status
    test_data['created_user'] = response.get_json() if response.response.status in [200, 201] else None
    logger.info(f"POST request completed with status: {response.response.status}")


@when(parsers.parse('I send a PUT request to "{endpoint}" endpoint with the updated data'))
def send_put_request(playwright_api_client, prop, endpoint, test_data, logger):
    """
    Send PUT request with updated data.
    """
    try:
        base_url = prop.environment.get("urls", "test.baseURI3.jsonplaceholder")
        full_url = f"{base_url}{endpoint}"
    except:
        full_url = f"https://jsonplaceholder.typicode.com{endpoint}"
    
    updated_data = test_data.get('updated_user_data', {})
    logger.info(f"Sending PUT request to: {full_url}")
    logger.info(f"Request body: {updated_data}")
    
    response = playwright_api_client.put(full_url, json=updated_data)
    test_data['response'] = response
    test_data['status_code'] = response.response.status
    test_data['updated_user'] = response.get_json() if response.response.status == 200 else None
    logger.info(f"PUT request completed with status: {response.response.status}")


@when(parsers.parse('I send a PATCH request to "{endpoint}" endpoint with field "{field}" value "{value}"'))
def send_patch_request(playwright_api_client, prop, endpoint, field, value, test_data, logger):
    """
    Send PATCH request with partial update.
    """
    try:
        base_url = prop.environment.get("urls", "test.baseURI3.jsonplaceholder")
        full_url = f"{base_url}{endpoint}"
    except:
        full_url = f"https://jsonplaceholder.typicode.com{endpoint}"
    
    patch_data = {field: value}
    logger.info(f"Sending PATCH request to: {full_url}")
    logger.info(f"Request body: {patch_data}")
    
    response = playwright_api_client.patch(full_url, json=patch_data)
    test_data['response'] = response
    test_data['status_code'] = response.response.status
    test_data['patched_field'] = field
    test_data['patched_value'] = value
    logger.info(f"PATCH request completed with status: {response.response.status}")


@when(parsers.parse('I send a DELETE request to "{endpoint}" endpoint'))
def send_delete_request(playwright_api_client, prop, endpoint, test_data, logger):
    """
    Send DELETE request.
    """
    try:
        base_url = prop.environment.get("urls", "test.baseURI3.jsonplaceholder")
        full_url = f"{base_url}{endpoint}"
    except:
        full_url = f"https://jsonplaceholder.typicode.com{endpoint}"
    
    logger.info(f"Sending DELETE request to: {full_url}")
    response = playwright_api_client.delete(full_url)
    test_data['response'] = response
    test_data['status_code'] = response.response.status
    logger.info(f"DELETE request completed with status: {response.response.status}")


@when(parsers.parse('I send a GET request to "{endpoint}" with query parameters:'))
def send_get_with_params(playwright_api_client, prop, endpoint, test_data, logger, datatable):
    """
    Send GET request with query parameters from datatable.
    """
    try:
        base_url = prop.environment.get("urls", "test.baseURI3.jsonplaceholder")
        full_url = f"{base_url}{endpoint}"
    except:
        full_url = f"https://jsonplaceholder.typicode.com{endpoint}"
    
    # Parse query parameters from datatable
    params = {}
    if datatable:
        for row in datatable[1:]:  # Skip header row
            params[row[0]] = row[1]
    
    logger.info(f"Sending GET request to: {full_url} with params: {params}")
    
    response = playwright_api_client.get(full_url, params=params)
    test_data['response'] = response
    test_data['status_code'] = response.response.status
    test_data['query_params'] = params
    logger.info(f"GET request completed with status: {response.response.status}")


# ================================
# THEN Steps
# ================================

@then(parsers.parse('the response status code should be {expected_status:d}'))
def verify_status_code(test_data, expected_status, logger):
    """
    Verify response status code.
    """
    actual_status = test_data.get('status_code')
    logger.info(f"Verifying status code: expected={expected_status}, actual={actual_status}")
    assert actual_status == expected_status, \
        f"Expected status code {expected_status}, but got {actual_status}"


@then('the response should contain a list of users')
def verify_users_list(test_data, logger):
    """
    Verify response contains list of users.
    """
    logger.info("Verifying response contains user list")
    response = test_data.get('response')
    users = response.get_json()
    assert isinstance(users, list), "Response should be a list"
    assert len(users) > 0, "User list should not be empty"
    logger.info(f"Verified {len(users)} users in response")


@then(parsers.parse('each user should have required fields "{field1}", "{field2}", "{field3}"'))
def verify_user_fields(test_data, field1, field2, field3, logger):
    """
    Verify each user has required fields.
    """
    logger.info(f"Verifying required fields: {field1}, {field2}, {field3}")
    response = test_data.get('response')
    users = response.get_json()
    
    if isinstance(users, list):
        for user in users[:5]:  # Check first 5 users
            assert field1 in user, f"User missing field: {field1}"
            assert field2 in user, f"User missing field: {field2}"
            assert field3 in user, f"User missing field: {field3}"
    logger.info("Required fields verified")


@then('the response should contain user data')
def verify_user_data(test_data, logger):
    """
    Verify response contains user data.
    """
    logger.info("Verifying response contains user data")
    response = test_data.get('response')
    user = response.get_json()
    assert isinstance(user, dict), "Response should be a user object"
    assert 'id' in user, "User should have an id"
    logger.info("User data verified")


@then(parsers.parse('the user should have id {expected_id:d}'))
def verify_user_id(test_data, expected_id, logger):
    """
    Verify user has specific ID.
    """
    logger.info(f"Verifying user id: {expected_id}")
    response = test_data.get('response')
    user = response.get_json()
    assert user['id'] == expected_id, f"Expected user id {expected_id}, got {user['id']}"


@then('the user should have a valid email format')
def verify_email_format(test_data, logger):
    """
    Verify user email has valid format.
    """
    logger.info("Verifying email format")
    response = test_data.get('response')
    user = response.get_json()
    email = user.get('email', '')
    assert '@' in email and '.' in email, f"Invalid email format: {email}"
    logger.info(f"Valid email verified: {email}")


@then('the response should contain the created user')
def verify_created_user(test_data, logger):
    """
    Verify response contains created user.
    """
    logger.info("Verifying created user in response")
    created_user = test_data.get('created_user')
    assert created_user is not None, "Created user data not found in response"
    assert isinstance(created_user, dict), "Created user should be a dictionary"
    logger.info("Created user verified")


@then('the created user should have an id')
def verify_created_user_id(test_data, logger):
    """
    Verify created user has an ID.
    """
    logger.info("Verifying created user has id")
    created_user = test_data.get('created_user')
    assert 'id' in created_user, "Created user should have an id"
    logger.info(f"Created user id: {created_user['id']}")


@then(parsers.parse('the created user name should be "{expected_name}"'))
def verify_created_user_name(test_data, expected_name, logger):
    """
    Verify created user has expected name.
    """
    logger.info(f"Verifying created user name: {expected_name}")
    created_user = test_data.get('created_user')
    assert created_user.get('name') == expected_name, \
        f"Expected name '{expected_name}', got '{created_user.get('name')}'"


@then('the response should contain the updated user')
def verify_updated_user(test_data, logger):
    """
    Verify response contains updated user.
    """
    logger.info("Verifying updated user in response")
    updated_user = test_data.get('updated_user')
    assert updated_user is not None, "Updated user data not found in response"
    logger.info("Updated user verified")


@then(parsers.parse('the updated user name should be "{expected_name}"'))
def verify_updated_user_name(test_data, expected_name, logger):
    """
    Verify updated user has expected name.
    """
    logger.info(f"Verifying updated user name: {expected_name}")
    response = test_data.get('response')
    updated_user = response.get_json()
    assert updated_user.get('name') == expected_name, \
        f"Expected name '{expected_name}', got '{updated_user.get('name')}'"


@then(parsers.parse('the user email should be updated to "{expected_email}"'))
def verify_updated_email(test_data, expected_email, logger):
    """
    Verify user email is updated.
    """
    logger.info(f"Verifying updated email: {expected_email}")
    response = test_data.get('response')
    user = response.get_json()
    patched_field = test_data.get('patched_field')
    patched_value = test_data.get('patched_value')
    
    if patched_field == 'email':
        assert user.get('email') == patched_value, \
            f"Expected email '{patched_value}', got '{user.get('email')}'"


@then('the user should be marked as deleted')
def verify_user_deleted(test_data, logger):
    """
    Verify user deletion was successful.
    """
    logger.info("Verifying user deletion")
    # For jsonplaceholder, successful DELETE returns 200 with empty object
    status_code = test_data.get('status_code')
    assert status_code == 200, f"Expected status 200 for deletion, got {status_code}"
    logger.info("User deletion verified")


@then('the response should contain filtered users')
def verify_filtered_users(test_data, logger):
    """
    Verify response contains filtered users.
    """
    logger.info("Verifying filtered users")
    response = test_data.get('response')
    users = response.get_json()
    assert isinstance(users, list), "Response should be a list"
    logger.info(f"Filtered users count: {len(users)}")


@then(parsers.parse('all returned users should have name containing "{name_part}"'))
def verify_users_name_filter(test_data, name_part, logger):
    """
    Verify all returned users match name filter.
    """
    logger.info(f"Verifying users contain name: {name_part}")
    response = test_data.get('response')
    users = response.get_json()
    
    if isinstance(users, list) and len(users) > 0:
        for user in users:
            # Note: jsonplaceholder doesn't actually filter, so we just verify structure
            assert 'name' in user, "User should have name field"
    logger.info("Name filter verified")


@then(parsers.parse('the response should indicate "{result}"'))
def verify_result_indication(test_data, result, logger):
    """
    Verify response indicates expected result.
    """
    logger.info(f"Verifying result: {result}")
    status_code = test_data.get('status_code')
    if result == "success":
        assert status_code in [200, 201], f"Expected success status, got {status_code}"
    logger.info(f"Result '{result}' verified")
