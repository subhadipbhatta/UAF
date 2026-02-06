"""
Step Definitions for Salesforce Opportunity Management
"""
import pytest
from datetime import datetime, timedelta
from pytest_bdd import scenarios, given, when, then, parsers
from collab.core.utils.logger_factory import LoggerFactory

# Import Page Objects
from pageobjects.pw_pages.LoginPage import LoginPage
from pageobjects.pw_pages.ContactsListPage import ContactsListPage
from pageobjects.pw_pages.NewContactPage import NewContactPage
from pageobjects.pw_pages.ContactDetailPage import ContactDetailPage
from pageobjects.pw_pages.OpportunitiesListPage import OpportunitiesListPage
from pageobjects.pw_pages.NewOpportunityPage import NewOpportunityPage
from pageobjects.pw_pages.OpportunityDetailPage import OpportunityDetailPage

# Load scenarios from feature file
scenarios('../../features/opportunity_management.feature')

logger = LoggerFactory.get_logger(__name__)


# Page Object Fixtures
@pytest.fixture
def login_page(page):
    return LoginPage(page)


@pytest.fixture
def contacts_list_page(page):
    return ContactsListPage(page)


@pytest.fixture
def new_contact_page(page):
    return NewContactPage(page)


@pytest.fixture
def contact_detail_page(page):
    return ContactDetailPage(page)


@pytest.fixture
def opportunities_list_page(page):
    return OpportunitiesListPage(page)


@pytest.fixture
def new_opportunity_page(page):
    return NewOpportunityPage(page)


@pytest.fixture
def opportunity_detail_page(page):
    return OpportunityDetailPage(page)


# Given Steps
@given(parsers.parse('I am logged into Salesforce with username "{username}" and password "{password}"'))
def login_to_salesforce(page, login_page, test_data, username, password):
    """Login to Salesforce"""
    logger.info(f"Logging into Salesforce with username: {username}")
    page.goto("https://login.salesforce.com")
    page.wait_for_load_state('domcontentloaded')
    
    login_page.input_text_tb_tb_username(username)
    login_page.input_text_tb_tb_password(password)
    login_page.click_btn_btn_login()
    
    page.wait_for_url("**/lightning/**", timeout=30000)
    logger.info("Successfully logged into Salesforce")


# When Steps - Contact Creation
@when('I navigate to Contacts tab')
def navigate_to_contacts(page):
    logger.info("Navigating to Contacts tab")
    page.goto(page.url.split('/lightning')[0] + "/lightning/o/Contact/home")
    page.wait_for_load_state('domcontentloaded')
    page.wait_for_timeout(2000)


@when('I click New button on Contacts page')
def click_new_contact(contacts_list_page):
    logger.info("Clicking New button on Contacts page")
    contacts_list_page.click_btn_btn_new()
    contacts_list_page.page.wait_for_timeout(3000)


@when(parsers.parse('I enter first name "{first_name}" and last name "{last_name}"'))
def enter_contact_name(new_contact_page, test_data, first_name, last_name):
    logger.info(f"Entering contact name: {first_name} {last_name}")
    new_contact_page.input_text_tb_tb_first_name(first_name)
    new_contact_page.input_text_tb_tb_last_name(last_name)
    test_data['contact_first_name'] = first_name
    test_data['contact_last_name'] = last_name


@when(parsers.parse('I enter email "{email}"'))
def enter_contact_email(new_contact_page, email):
    logger.info(f"Entering email: {email}")
    new_contact_page.input_text_tb_tb_email(email)


@when(parsers.parse('I enter phone "{phone}"'))
def enter_contact_phone(new_contact_page, phone):
    logger.info(f"Entering phone: {phone}")
    new_contact_page.input_text_tb_tb_phone(phone)


@when(parsers.parse('I select account "{account_name}"'))
def select_account_for_contact(page, new_contact_page, account_name):
    """Select account from searchable combobox"""
    logger.info(f"Selecting account: {account_name}")
    
    # Type in search field
    new_contact_page.input_text_tb_tb_account_search_slow(account_name, delay=100)
    page.wait_for_timeout(1500)
    
    # Click the matching option
    new_contact_page.click_opt_opt_account_value_dynamic(account_name)
    logger.info(f"Account selected: {account_name}")


@when('I click Save on New Contact page')
def save_contact(new_contact_page, test_data):
    logger.info("Clicking Save button")
    new_contact_page.click_btn_btn_save()
    new_contact_page.page.wait_for_timeout(3000)
    # Store contact URL for later deletion
    test_data['contact_url'] = new_contact_page.page.url


# When Steps - Opportunity Creation
@when('I navigate to Opportunities tab')
def navigate_to_opportunities(page):
    logger.info("Navigating to Opportunities tab")
    page.goto(page.url.split('/lightning')[0] + "/lightning/o/Opportunity/home")
    page.wait_for_load_state('domcontentloaded')
    page.wait_for_timeout(2000)


@when('I click New button on Opportunities page')
def click_new_opportunity(opportunities_list_page):
    logger.info("Clicking New button on Opportunities page")
    opportunities_list_page.click_btn_btn_new()
    opportunities_list_page.page.wait_for_timeout(3000)


@when(parsers.parse('I enter opportunity name "{opp_name}"'))
def enter_opportunity_name(new_opportunity_page, test_data, opp_name):
    logger.info(f"Entering opportunity name: {opp_name}")
    new_opportunity_page.input_text_tb_tb_opportunity_name(opp_name)
    test_data['opportunity_name'] = opp_name


@when(parsers.parse('I enter close date as {days} days from today'))
def enter_close_date(new_opportunity_page, days):
    logger.info(f"Entering close date as {days} days from today")
    close_date = datetime.now() + timedelta(days=int(days))
    date_str = close_date.strftime('%d/%m/%Y')
    new_opportunity_page.input_text_tb_tb_close_date(date_str)


@when(parsers.parse('I select stage as "{stage}"'))
def select_stage(page, new_opportunity_page, stage):
    logger.info(f"Selecting stage: {stage}")
    new_opportunity_page.click_cmb_cmb_stage()
    page.wait_for_timeout(500)
    new_opportunity_page.click_opt_opt_stage_value_dynamic(stage)


@when(parsers.parse('I enter amount "{amount}"'))
def enter_amount(new_opportunity_page, amount):
    logger.info(f"Entering amount: {amount}")
    new_opportunity_page.input_text_tb_tb_amount(amount)


@when(parsers.parse('I select type as "{opp_type}"'))
def select_type(page, new_opportunity_page, opp_type):
    logger.info(f"Selecting type: {opp_type}")
    new_opportunity_page.click_cmb_cmb_type()
    page.wait_for_timeout(500)
    new_opportunity_page.click_opt_opt_type_value_dynamic(opp_type)


@when(parsers.parse('I enter probability "{probability}"'))
def enter_probability(new_opportunity_page, probability):
    logger.info(f"Entering probability: {probability}")
    new_opportunity_page.input_text_tb_tb_probability(probability)


@when('I click Save on New Opportunity page')
def save_opportunity(new_opportunity_page, test_data):
    logger.info("Clicking Save button")
    new_opportunity_page.click_btn_btn_save()
    new_opportunity_page.page.wait_for_timeout(3000)
    # Store opportunity URL for later deletion
    test_data['opportunity_url'] = new_opportunity_page.page.url


# When Steps - Deletion
@when('I delete the created opportunity')
def delete_opportunity(page, opportunity_detail_page, test_data):
    logger.info("Deleting opportunity")
    # Navigate to opportunity if not already there
    if 'opportunity_url' in test_data:
        page.goto(test_data['opportunity_url'])
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(2000)
    
    opportunity_detail_page.click_btn_btn_show_more_actions()
    page.wait_for_timeout(500)
    opportunity_detail_page.click_mnu_mnu_delete()
    page.wait_for_timeout(500)
    opportunity_detail_page.click_btn_btn_delete_confirm()
    page.wait_for_timeout(2000)


@when('I navigate to the created contact')
def navigate_to_contact(page, test_data):
    logger.info("Navigating to created contact")
    if 'contact_url' in test_data:
        page.goto(test_data['contact_url'])
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(2000)


@when('I delete the created contact')
def delete_contact(page, contact_detail_page):
    logger.info("Deleting contact")
    contact_detail_page.click_btn_btn_show_more_actions()
    page.wait_for_timeout(500)
    contact_detail_page.click_mnu_mnu_delete()
    page.wait_for_timeout(500)
    contact_detail_page.click_btn_btn_delete_confirm()
    page.wait_for_timeout(2000)


# Then Steps - Verification
@then(parsers.parse('I should see contact "{contact_name}" is created successfully'))
def verify_contact_created(page, contact_name):
    logger.info(f"Verifying contact '{contact_name}' is created")
    page.wait_for_url("**/lightning/r/Contact/**", timeout=10000)
    assert "/Contact/" in page.url, "Not on contact detail page"
    logger.info("Contact created successfully")


@then(parsers.parse('I should see opportunity "{opp_name}" is created successfully'))
def verify_opportunity_created(page, opp_name):
    logger.info(f"Verifying opportunity '{opp_name}' is created")
    page.wait_for_url("**/lightning/r/Opportunity/**", timeout=10000)
    assert "/Opportunity/" in page.url, "Not on opportunity detail page"
    logger.info("Opportunity created successfully")


@then('the opportunity should be deleted successfully')
def verify_opportunity_deleted(page):
    logger.info("Verifying opportunity is deleted")
    page.wait_for_timeout(2000)
    # Check if redirected away from opportunity detail page
    assert "/Opportunity/" not in page.url or "/list" in page.url
    logger.info("Opportunity deleted successfully")


@then('the contact should be deleted successfully')
def verify_contact_deleted(page):
    logger.info("Verifying contact is deleted")
    page.wait_for_timeout(2000)
    # Check if redirected away from contact detail page
    assert "/Contact/" not in page.url or "/list" in page.url
    logger.info("Contact deleted successfully")
