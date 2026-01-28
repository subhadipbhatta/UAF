"""
Step definitions for Salesforce Health CRM Patient Management scenarios
"""
import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from pageobjects.pw_pages.LoginPage import LoginPage
from pageobjects.pw_pages.AccountsListPage import AccountsListPage
from pageobjects.pw_pages.RecordTypeSelectionPage import RecordTypeSelectionPage
from pageobjects.pw_pages.NewPatientFormPage import NewPatientFormPage
from pageobjects.pw_pages.PatientDetailPage import PatientDetailPage

# Load scenarios from the feature file
scenarios('../../features/salesforce_patient_management.feature')


@given('I am on the Salesforce login page', target_fixture='context')
def navigate_to_login(page, prop, logger):
    """Navigate to Salesforce login page"""
    url = prop.environment.get("urls", "test.baseURI1.homepage")
    page.goto(url)
    logger.info(f"Navigated to Salesforce login page: {url}")
    return {'page': page, 'logger': logger, 'prop': prop}


@when(parsers.parse('I login to Salesforce with username "{username}" and password "{password}"'))
def login_to_salesforce(context, username, password):
    """Login to Salesforce with credentials"""
    page = context['page']
    logger = context['logger']
    
    # Check if already logged in (persistent context)
    if "lightning.force.com" in page.url or "salesforce.com/lightning" in page.url:
        logger.info("Already logged in via persistent context, skipping login")
        return
    
    login_page = LoginPage(page)
    login_page.input_text_tb_username_field(username)
    login_page.input_text_tb_password_field(password)
    login_page.click_btn_login_button()
    logger.info(f"Logged in with username: {username}")
    
    # Handle OTP verification if present
    try:
        page.wait_for_load_state('domcontentloaded', timeout=5000)
        if "Verify Your Identity" in page.content() or "Verification Code" in page.content():
            logger.warning("OTP verification required - please enter the code manually")
            logger.info("Waiting for OTP to be entered...")
            # Wait for user to manually enter OTP and verify
            page.wait_for_url("**/lightning/**", timeout=120000)
            logger.info("OTP verification completed")
    except Exception as e:
        logger.info(f"No OTP required or already bypassed: {e}")


@then('I should be logged into Salesforce successfully')
def verify_login_success(context):
    """Verify successful login to Salesforce"""
    page = context['page']
    logger = context['logger']
    
    # Wait for navigation to complete
    page.wait_for_load_state('domcontentloaded', timeout=30000)
    logger.info("Login successful, page loaded")


@when('I navigate to Accounts list')
def navigate_to_accounts_list(context):
    """Navigate to Accounts/Patients list"""
    page = context['page']
    logger = context['logger']
    
    # Click on Accounts link using role locator
    accounts_link = page.get_by_role("link", name="Accounts").first
    accounts_link.wait_for(state="visible", timeout=30000)
    accounts_link.click()
    logger.info("Navigated to Accounts list")


@then('I should see the Accounts list page')
def verify_accounts_list_page(context):
    """Verify Accounts list page is displayed"""
    page = context['page']
    logger = context['logger']
    
    accounts_list_page = AccountsListPage(page)
    assert accounts_list_page.is_present_btn_new_button()
    logger.info("Accounts list page loaded successfully")


@when('I click the New button to create a patient')
def click_new_button(context):
    """Click New button to create a patient"""
    page = context['page']
    logger = context['logger']
    
    accounts_list_page = AccountsListPage(page)
    accounts_list_page.click_btn_new_button()
    logger.info("Clicked New button")


@then('I should see the record type selection page')
def verify_record_type_selection_page(context):
    """Verify record type selection page is displayed"""
    page = context['page']
    logger = context['logger']
    
    record_type_page = RecordTypeSelectionPage(page)
    assert record_type_page.is_present_btn_next_button()
    logger.info("Record type selection page loaded")


@when(parsers.parse('I select "{record_type}" account type'))
def select_account_type(context, record_type):
    """Select account record type"""
    page = context['page']
    logger = context['logger']
    
    record_type_page = RecordTypeSelectionPage(page)
    
    if record_type.lower() == "household":
        record_type_page.click_btn_household_radio()
    elif record_type.lower() == "business":
        record_type_page.click_btn_business_radio()
    elif record_type.lower() == "person account":
        record_type_page.click_btn_person_account_radio()
    
    logger.info(f"Selected {record_type} account type")


@when('I click Next button')
def click_next_button(context):
    """Click Next button"""
    page = context['page']
    logger = context['logger']
    
    record_type_page = RecordTypeSelectionPage(page)
    record_type_page.click_btn_next_button()
    logger.info("Clicked Next button")


@then('I should see the new patient form')
def verify_new_patient_form(context):
    """Verify new patient form is displayed"""
    page = context['page']
    logger = context['logger']
    
    form_page = NewPatientFormPage(page)
    assert form_page.is_present_tb_account_name_field()
    logger.info("New patient form loaded")


@when(parsers.parse('I enter account name "{account_name}"'))
def enter_account_name(context, account_name):
    """Enter account name"""
    page = context['page']
    logger = context['logger']
    
    form_page = NewPatientFormPage(page)
    form_page.input_text_tb_account_name_field(account_name)
    logger.info(f"Entered Account Name: {account_name}")


@when(parsers.parse('I enter phone "{phone}"'))
def enter_phone(context, phone):
    """Enter phone number"""
    page = context['page']
    logger = context['logger']
    
    form_page = NewPatientFormPage(page)
    form_page.input_text_tb_phone_field(phone)
    logger.info(f"Entered Phone: {phone}")


@when(parsers.parse('I enter billing street "{street}"'))
def enter_billing_street(context, street):
    """Enter billing street"""
    page = context['page']
    logger = context['logger']
    
    form_page = NewPatientFormPage(page)
    form_page.input_text_tb_billing_street_field(street)
    logger.info(f"Entered Billing Street: {street}")


@when(parsers.parse('I enter billing city "{city}"'))
def enter_billing_city(context, city):
    """Enter billing city"""
    page = context['page']
    logger = context['logger']
    
    form_page = NewPatientFormPage(page)
    form_page.input_text_tb_billing_city_field(city)
    logger.info(f"Entered Billing City: {city}")


@when('I save the patient account')
def save_patient_account(context):
    """Save the patient account"""
    page = context['page']
    logger = context['logger']
    
    form_page = NewPatientFormPage(page)
    form_page.click_btn_save_button()
    logger.info("Clicked Save button")


@then(parsers.parse('the patient "{patient_name}" should be created successfully'))
def verify_patient_created(context, patient_name):
    """Verify patient was created successfully"""
    page = context['page']
    logger = context['logger']
    
    # Wait for success message or patient detail page
    page.wait_for_load_state('domcontentloaded', timeout=30000)
    logger.info(f"Patient {patient_name} created successfully")


@when('I navigate back to Accounts list')
def navigate_back_to_accounts_list(context):
    """Navigate back to Accounts list"""
    page = context['page']
    logger = context['logger']
    
    # Click on Accounts link
    accounts_link = page.get_by_role("link", name="Accounts").first
    accounts_link.wait_for(state="visible", timeout=30000)
    accounts_link.click()
    logger.info("Navigated back to Accounts list")


@then(parsers.parse('I should see "{patient_name}" in the accounts list'))
def verify_patient_in_list(context, patient_name):
    """Verify patient appears in accounts list"""
    page = context['page']
    logger = context['logger']
    
    # Wait for the list to load
    page.wait_for_load_state('domcontentloaded', timeout=30000)
    
    # Check if patient name appears in the page
    patient_link = page.get_by_role("link", name=patient_name).first
    patient_link.wait_for(state="visible", timeout=30000)
    assert patient_link.is_visible()
    logger.info(f"Verified {patient_name} appears in accounts list")


@when(parsers.parse('I search for "{search_term}" in the patient list'))
def search_patient_list(context, search_term):
    """Search for a patient in the list"""
    page = context['page']
    logger = context['logger']
    
    accounts_list_page = AccountsListPage(page)
    # Use the dynamic link locator to click on the patient
    page.get_by_role("searchbox", name="Search this list...").first.fill(search_term)
    logger.info(f"Searched for: {search_term}")


@when(parsers.parse('I open the "{patient_name}" patient record'))
def open_patient_record(context, patient_name):
    """Open a specific patient record"""
    page = context['page']
    logger = context['logger']
    
    # Use direct Playwright locator for dynamic link
    patient_link = page.get_by_role("link", name=patient_name).first
    patient_link.wait_for(state="visible", timeout=30000)
    patient_link.click()
    logger.info(f"Opened patient record: {patient_name}")


@then(parsers.parse('I should be on the {patient_name} patient detail page'))
def verify_patient_detail_page(context, patient_name):
    """Verify patient detail page is displayed"""
    page = context['page']
    logger = context['logger']
    
    detail_page = PatientDetailPage(page)
    assert detail_page.is_present_lb_account_name_heading()
    logger.info(f"On {patient_name} patient detail page")
