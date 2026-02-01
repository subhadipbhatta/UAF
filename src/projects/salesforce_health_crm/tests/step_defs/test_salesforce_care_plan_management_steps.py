"""
Step definitions for Salesforce Health Cloud Care Plan Management
Auto-generated for BDD test automation
"""
import pytest
from pytest_bdd import scenarios, given, when, then, parsers

from collab.core.utils.logger_factory import LoggerFactory

# Import Page Objects
from projects.salesforce_health_crm.pageobjects.pw_pages.LoginPage import LoginPage
from projects.salesforce_health_crm.pageobjects.pw_pages.AccountsListPage import AccountsListPage
from projects.salesforce_health_crm.pageobjects.pw_pages.NewPatientFormPage import NewPatientFormPage
from projects.salesforce_health_crm.pageobjects.pw_pages.RecordTypeSelectionPage import RecordTypeSelectionPage
from projects.salesforce_health_crm.pageobjects.pw_pages.PatientDetailPage import PatientDetailPage
from projects.salesforce_health_crm.pageobjects.pw_pages.CarePlanFormPage import CarePlanFormPage
from projects.salesforce_health_crm.pageobjects.pw_pages.CarePlanDetailPage import CarePlanDetailPage
from projects.salesforce_health_crm.pageobjects.pw_pages.CareActivityFormPage import CareActivityFormPage
from projects.salesforce_health_crm.pageobjects.pw_pages.HomeDashboardPage import HomeDashboardPage

# Load scenarios from feature file
scenarios('../../features/salesforce_care_plan_management.feature')

logger = LoggerFactory.get_logger("CARE_PLAN_TEST")


# ==================== Page Object Fixtures ====================

@pytest.fixture
def login_page(page):
    """Login page object fixture."""
    return LoginPage(page)


@pytest.fixture
def accounts_list_page(page):
    """Accounts list page object fixture."""
    return AccountsListPage(page)


@pytest.fixture
def new_patient_form_page(page):
    """New patient form page object fixture."""
    return NewPatientFormPage(page)


@pytest.fixture
def record_type_selection_page(page):
    """Record type selection page object fixture."""
    return RecordTypeSelectionPage(page)


@pytest.fixture
def patient_detail_page(page):
    """Patient detail page object fixture."""
    return PatientDetailPage(page)


@pytest.fixture
def care_plan_form_page(page):
    """Care plan form page object fixture."""
    return CarePlanFormPage(page)


@pytest.fixture
def care_plan_detail_page(page):
    """Care plan detail page object fixture."""
    return CarePlanDetailPage(page)


@pytest.fixture
def care_activity_form_page(page):
    """Care activity form page object fixture."""
    return CareActivityFormPage(page)


@pytest.fixture
def home_dashboard_page(page):
    """Home dashboard page object fixture."""
    return HomeDashboardPage(page)


# ==================== Background Steps ====================

@given('the user is logged into Salesforce Health Cloud')
def user_logged_in(page, login_page, prop, logger):
    """Login to Salesforce Health Cloud."""
    logger.info("Logging into Salesforce Health Cloud")
    base_url = prop.get("urls", "test.baseURI1.homepage")
    page.goto(base_url)
    
    # Wait for login page to load and enter credentials
    login_page.input_text_tb_username_field("amit_mittal-qpmg@force.com")
    login_page.input_text_tb_password_field("epam@1234")
    login_page.click_btn_login_button()
    
    # Wait for manual MFA verification if needed
    page.wait_for_timeout(5000)
    logger.info("Login initiated - MFA may be required")


# ==================== Navigation Steps ====================

@given('the user navigates to Accounts list')
@when('the user navigates to Accounts list')
def navigate_to_accounts(page, home_dashboard_page, accounts_list_page, logger):
    """Navigate to Accounts/Patients list."""
    logger.info("Navigating to Accounts list")
    home_dashboard_page.click_link_accounts_nav_item()
    assert accounts_list_page.is_present_btn_new_button()
    logger.info("Accounts list page loaded")


@when('the user navigates to home dashboard')
def navigate_to_home(home_dashboard_page, logger):
    """Navigate to home dashboard."""
    logger.info("Navigating to home dashboard")
    home_dashboard_page.click_link_home_nav_item()
    logger.info("Home dashboard loaded")


# ==================== Patient Creation Steps ====================

@when('the user clicks the New button to create patient')
def click_new_patient(accounts_list_page, logger):
    """Click New button on accounts list."""
    logger.info("Clicking New button to create patient")
    accounts_list_page.click_btn_new_button()


@when(parsers.parse('the user selects "{record_type}" record type'))
def select_record_type(record_type_selection_page, record_type, logger):
    """Select record type for new account."""
    logger.info(f"Selecting record type: {record_type}")
    record_type_selection_page.click_rbtn_record_type_option_dynamic(record_type)
    record_type_selection_page.click_btn_next_button()


@when(parsers.parse('the user enters first name "{first_name}" and last name "{last_name}"'))
def enter_patient_name(new_patient_form_page, first_name, last_name, logger):
    """Enter patient first and last name."""
    logger.info(f"Entering patient name: {first_name} {last_name}")
    new_patient_form_page.input_text_tb_first_name_field(first_name)
    new_patient_form_page.input_text_tb_last_name_field(last_name)


@when(parsers.parse('the user enters email "{email}"'))
def enter_email(new_patient_form_page, email, logger):
    """Enter patient email."""
    logger.info(f"Entering email: {email}")
    new_patient_form_page.input_text_tb_email_field(email)


@when(parsers.parse('the user enters phone "{phone}"'))
def enter_phone(new_patient_form_page, phone, logger):
    """Enter patient phone."""
    logger.info(f"Entering phone: {phone}")
    new_patient_form_page.input_text_tb_phone_field(phone)


@when(parsers.parse('the user enters street address "{address}"'))
def enter_address(new_patient_form_page, address, logger):
    """Enter patient street address."""
    logger.info(f"Entering address: {address}")
    new_patient_form_page.input_text_tb_street_field(address)


@when(parsers.parse('the user enters city "{city}"'))
def enter_city(new_patient_form_page, city, logger):
    """Enter patient city."""
    logger.info(f"Entering city: {city}")
    new_patient_form_page.input_text_tb_city_field(city)


@when('the user clicks Save button')
def click_save_patient(new_patient_form_page, logger):
    """Click Save button to save patient."""
    logger.info("Clicking Save button")
    new_patient_form_page.click_btn_save_button()


@then('the patient account should be saved successfully')
def verify_patient_saved(patient_detail_page, logger):
    """Verify patient account was saved."""
    logger.info("Verifying patient account saved")
    assert patient_detail_page.is_present_lb_account_name_heading()
    logger.info("Patient account saved successfully")


# ==================== Patient Search & Verification Steps ====================

@then(parsers.parse('the patient "{patient_name}" should appear in accounts list'))
def verify_patient_in_list(accounts_list_page, patient_name, logger):
    """Verify patient appears in accounts list."""
    logger.info(f"Verifying patient {patient_name} in accounts list")
    assert accounts_list_page.is_present_link_account_link_dynamic_dynamic(patient_name)
    logger.info(f"Patient {patient_name} found in list")


@when(parsers.parse('the user searches for "{search_term}" in patient list'))
def search_patient(accounts_list_page, search_term, logger):
    """Search for patient in list."""
    logger.info(f"Searching for: {search_term}")
    accounts_list_page.input_text_tb_search_box(search_term)
    accounts_list_page.click_btn_refresh_button()


@when(parsers.parse('the user opens the patient record "{patient_name}"'))
def open_patient_record(accounts_list_page, patient_name, logger):
    """Open patient record from list."""
    logger.info(f"Opening patient record: {patient_name}")
    accounts_list_page.click_link_account_link_dynamic_dynamic(patient_name)


# ==================== Care Plan Creation Steps ====================

@when('the user clicks to create Care Plan')
def click_create_care_plan(patient_detail_page, logger):
    """Click to create a care plan."""
    logger.info("Clicking to create Care Plan")
    patient_detail_page.click_tab_related_tab()
    patient_detail_page.click_btn_new_care_plan_button()


@when(parsers.parse('the user enters care plan name "{care_plan_name}"'))
def enter_care_plan_name(care_plan_form_page, care_plan_name, logger):
    """Enter care plan name."""
    logger.info(f"Entering care plan name: {care_plan_name}")
    care_plan_form_page.input_text_tb_care_plan_name_field(care_plan_name)


@when(parsers.parse('the user adds care activity "{activity_name}"'))
def add_care_activity(care_plan_detail_page, care_activity_form_page, activity_name, logger):
    """Add a care activity to the care plan."""
    logger.info(f"Adding care activity: {activity_name}")
    care_plan_detail_page.click_btn_new_care_activity_button()
    care_activity_form_page.input_text_tb_activity_name_field(activity_name)
    care_activity_form_page.click_btn_save_button()


@when(parsers.parse('the user sets care plan status to "{status}"'))
def set_care_plan_status(care_plan_form_page, status, logger):
    """Set care plan status."""
    logger.info(f"Setting care plan status to: {status}")
    care_plan_form_page.click_cmb_status_combobox()
    care_plan_form_page.click_opt_status_option_dynamic_dynamic(status)


@when('the user saves the care plan')
def save_care_plan(care_plan_form_page, logger):
    """Save the care plan."""
    logger.info("Saving care plan")
    care_plan_form_page.click_btn_save_button()


@then("the care plan should appear in patient's record")
def verify_care_plan_in_patient(patient_detail_page, logger):
    """Verify care plan appears in patient's record."""
    logger.info("Verifying care plan in patient's record")
    patient_detail_page.click_tab_related_tab()
    assert patient_detail_page.is_present_div_care_plans_related_list()
    logger.info("Care plan found in patient's record")


# ==================== Dashboard Verification Steps ====================

@then(parsers.parse('the patient "{patient_name}" should appear in recent records'))
def verify_patient_in_recent(home_dashboard_page, patient_name, logger):
    """Verify patient appears in recent records."""
    logger.info(f"Verifying {patient_name} in recent records")
    assert home_dashboard_page.is_present_link_recent_record_link_dynamic_dynamic(patient_name)
    logger.info(f"Patient {patient_name} found in recent records")


@then(parsers.parse('the care plan "{care_plan_name}" should be listed in active care plans widget'))
def verify_care_plan_in_widget(home_dashboard_page, care_plan_name, logger):
    """Verify care plan appears in active care plans widget."""
    logger.info(f"Verifying {care_plan_name} in active care plans widget")
    assert home_dashboard_page.is_present_link_care_plan_in_widget_dynamic_dynamic(care_plan_name)
    logger.info(f"Care plan {care_plan_name} found in widget")
