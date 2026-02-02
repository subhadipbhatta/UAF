import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from collab.core.utils.logger_factory import LoggerFactory
from projects.salesforce_health_crm01.pageobjects.pw_pages.LoginPage import LoginPage
from projects.salesforce_health_crm01.pageobjects.pw_pages.HomeDashboardPage import HomeDashboardPage
from projects.salesforce_health_crm01.pageobjects.pw_pages.AppLauncherDialogPage import AppLauncherDialogPage
from projects.salesforce_health_crm01.pageobjects.pw_pages.AccountsListPage import AccountsListPage
from projects.salesforce_health_crm01.pageobjects.pw_pages.RecordTypeSelectionPage import RecordTypeSelectionPage
from projects.salesforce_health_crm01.pageobjects.pw_pages.NewPatientFormPage import NewPatientFormPage
from projects.salesforce_health_crm01.pageobjects.pw_pages.PatientDetailPage import PatientDetailPage

scenarios('../../features/salesforce_patient_management.feature')
logger = LoggerFactory.get_logger("SALESFORCE_PATIENT_TEST")


# Page Object Fixtures
@pytest.fixture
def login_page(playwright_browser_context):
    page = playwright_browser_context['page']
    return LoginPage(page)


@pytest.fixture
def home_dashboard_page(playwright_browser_context):
    page = playwright_browser_context['page']
    return HomeDashboardPage(page)


@pytest.fixture
def app_launcher_page(playwright_browser_context):
    page = playwright_browser_context['page']
    return AppLauncherDialogPage(page)


@pytest.fixture
def accounts_list_page(playwright_browser_context):
    page = playwright_browser_context['page']
    return AccountsListPage(page)


@pytest.fixture
def record_type_page(playwright_browser_context):
    page = playwright_browser_context['page']
    return RecordTypeSelectionPage(page)


@pytest.fixture
def new_patient_form_page(playwright_browser_context):
    page = playwright_browser_context['page']
    return NewPatientFormPage(page)


@pytest.fixture
def patient_detail_page(playwright_browser_context):
    page = playwright_browser_context['page']
    return PatientDetailPage(page)


# Given Steps
@given('the user is on the Salesforce login page')
def navigate_to_login(playwright_browser_context, prop):
    page = playwright_browser_context['page']
    from collab.ui.base.base_page_playwright import BasePagePlaywright
    base_page = BasePagePlaywright(page)
    base_url = prop.environment.get("urls", "test.baseURI1.homepage")
    logger.info(f"Navigating to Salesforce login page: {base_url}")
    base_page.open_url(base_url)


# When Steps - Login
@when(parsers.parse('the user enters username "{username}"'))
def enter_username(login_page, username):
    logger.info(f"Entering username: {username}")
    login_page.input_text_tb_username_field(username)


@when(parsers.parse('the user enters password "{password}"'))
def enter_password(login_page, password):
    logger.info("Entering password")
    login_page.input_text_tb_password_field(password)


@when('the user clicks the login button')
def click_login(login_page):
    logger.info("Clicking login button")
    login_page.click_btn_login_button()


@when('the user waits for MFA verification if required')
def wait_for_mfa(playwright_browser_context):
    page = playwright_browser_context['page']
    logger.info("Waiting for potential MFA verification")
    # Wait longer for page to settle - may need manual MFA entry
    # If MFA page appears, user has 60 seconds to enter code manually
    page.wait_for_timeout(60000)
    # Wait for either home page or lightning to load
    try:
        page.wait_for_url("**/lightning/**", timeout=30000)
        logger.info("Successfully navigated to Lightning Experience")
    except Exception as e:
        logger.warning(f"Timeout waiting for Lightning page: {e}")


# When Steps - Navigation
@when('the user clicks the app launcher button')
def click_app_launcher(home_dashboard_page):
    logger.info("Clicking App Launcher button")
    home_dashboard_page.click_btn_app_launcher_button()


@when(parsers.parse('the user searches for "{search_term}" in app launcher'))
def search_in_app_launcher(app_launcher_page, search_term):
    logger.info(f"Searching for: {search_term}")
    app_launcher_page.type_and_select_cmb_search_apps_combobox(search_term)


@when(parsers.parse('the user selects "{app_name}" from the search results'))
def select_app_from_launcher(app_launcher_page, app_name):
    logger.info(f"Selecting app: {app_name}")
    app_launcher_page.click_opt_app_option_dynamic_dynamic(app_name)


# When Steps - Accounts List
@when('the user clicks the new button on accounts list')
def click_new_account(accounts_list_page):
    logger.info("Clicking New button on Accounts list")
    accounts_list_page.click_btn_new_button()


# When Steps - Record Type Selection
@when(parsers.parse('the user selects "{record_type}" record type'))
def select_record_type(record_type_page, record_type):
    logger.info(f"Selecting record type: {record_type}")
    if record_type == "Person Account":
        record_type_page.click_rbtn_person_account_radio()
    elif record_type == "Household":
        record_type_page.click_rbtn_household_radio()
    elif record_type == "Business":
        record_type_page.click_rbtn_business_radio()


@when('the user clicks the next button')
def click_next(record_type_page):
    logger.info("Clicking Next button")
    record_type_page.click_btn_next_button()


# When Steps - Patient Form
@when(parsers.parse('the user enters first name "{first_name}"'))
def enter_first_name(new_patient_form_page, first_name):
    logger.info(f"Entering first name: {first_name}")
    new_patient_form_page.input_text_tb_first_name_field(first_name)


@when(parsers.parse('the user enters last name "{last_name}"'))
def enter_last_name(new_patient_form_page, last_name):
    logger.info(f"Entering last name: {last_name}")
    new_patient_form_page.input_text_tb_last_name_field(last_name)


@when(parsers.parse('the user enters email "{email}"'))
def enter_email(new_patient_form_page, email):
    logger.info(f"Entering email: {email}")
    new_patient_form_page.input_text_tb_email_field(email)


@when(parsers.parse('the user enters phone "{phone}"'))
def enter_phone(new_patient_form_page, phone):
    logger.info(f"Entering phone: {phone}")
    new_patient_form_page.input_text_tb_phone_field(phone)


@when(parsers.parse('the user enters billing street "{street}"'))
def enter_billing_street(new_patient_form_page, street):
    logger.info(f"Entering billing street: {street}")
    new_patient_form_page.input_text_tb_billing_street_field(street)


@when(parsers.parse('the user enters billing city "{city}"'))
def enter_billing_city(new_patient_form_page, city):
    logger.info(f"Entering billing city: {city}")
    new_patient_form_page.input_text_tb_billing_city_field(city)


@when('the user clicks the save button')
def click_save(new_patient_form_page, playwright_browser_context):
    page = playwright_browser_context['page']
    logger.info("Clicking Save button")
    new_patient_form_page.click_btn_save_button()
    # Wait for save operation and page navigation
    logger.info("Waiting for save operation to complete...")
    page.wait_for_timeout(10000)
    logger.info(f"After save - Current URL: {page.url}")


# Then Steps - Verification
@then('the user should see the patient detail page')
def verify_patient_detail_page(patient_detail_page, playwright_browser_context):
    page = playwright_browser_context['page']
    logger.info("Verifying patient detail page is displayed")
    logger.info(f"Current URL: {page.url}")
    # Take screenshot for debugging
    page.screenshot(path="debug_patient_detail_page.png")
    logger.info("Screenshot saved to debug_patient_detail_page.png")
    # Wait for page to fully load
    page.wait_for_timeout(5000)
    assert patient_detail_page.is_present_btn_follow_button(), f"Patient detail page not displayed. Current URL: {page.url}"


@then(parsers.parse('the patient name should be displayed as "{patient_name}"'))
def verify_patient_name(patient_detail_page, patient_name):
    logger.info(f"Verifying patient name: {patient_name}")
    actual_name = patient_detail_page.get_text_lb_patient_name_heading()
    assert patient_name in actual_name, f"Expected '{patient_name}' but got '{actual_name}'"


@then('the phone number should be displayed')
def verify_phone_displayed(patient_detail_page, playwright_browser_context):
    page = playwright_browser_context['page']
    logger.info("Verifying phone number is displayed")
    # Use count to check if any phone links exist (avoids strict mode issues)
    phone_links = page.locator("a[href^='tel:']")
    count = phone_links.count()
    assert count > 0, f"Phone number not displayed, found {count} phone links"
    logger.info(f"Found {count} phone links on the page")


@then('the email should be displayed')
def verify_email_displayed(patient_detail_page, playwright_browser_context):
    page = playwright_browser_context['page']
    logger.info("Verifying email is displayed")
    # Use count to check if any email links exist (avoids strict mode issues)
    email_links = page.locator("a[href^='mailto:']")
    count = email_links.count()
    assert count > 0, f"Email not displayed, found {count} email links"
    logger.info(f"Found {count} email links on the page")
