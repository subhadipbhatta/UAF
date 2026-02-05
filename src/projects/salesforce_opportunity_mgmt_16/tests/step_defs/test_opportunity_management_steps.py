"""
Step Definitions for Salesforce Opportunity Management
"""
import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from collab.core.utils.logger_factory import LoggerFactory

# Import page objects
from pageobjects.pw_pages.LoginPage import LoginPage
from pageobjects.pw_pages.OpportunitiesListPage import OpportunitiesListPage
from pageobjects.pw_pages.NewOpportunityPage import NewOpportunityPage
from pageobjects.pw_pages.OpportunityDetailPage import OpportunityDetailPage

# Load feature file
scenarios('../../features/opportunity_management.feature')

# Get logger
logger = LoggerFactory.get_logger("BDD_TEST")


@pytest.fixture
def login_page(page):
    """Initialize LoginPage"""
    return LoginPage(page)


@pytest.fixture
def opportunities_list_page(page):
    """Initialize OpportunitiesListPage"""
    return OpportunitiesListPage(page)


@pytest.fixture
def new_opportunity_page(page):
    """Initialize NewOpportunityPage"""
    return NewOpportunityPage(page)


@pytest.fixture
def opportunity_detail_page(page):
    """Initialize OpportunityDetailPage"""
    return OpportunityDetailPage(page)


@given(parsers.parse('I am logged into Salesforce with username "{username}" and password "{password}"'))
def login_to_salesforce(page, login_page, username, password):
    """Login to Salesforce"""
    logger.info(f"Logging into Salesforce with username: {username}")
    
    # Navigate to Salesforce login page
    page.goto("https://login.salesforce.com")
    page.wait_for_load_state('domcontentloaded')
    
    # Enter credentials
    login_page.input_text_tb_tb_username(username)
    login_page.input_text_tb_tb_password(password)
    
    # Click login
    login_page.click_btn_btn_login()
    
    # Wait for successful login by URL change
    page.wait_for_url("**/lightning/**", timeout=30000)
    logger.info("Successfully logged into Salesforce")


@when('I navigate to Opportunities tab')
def navigate_to_opportunities(page):
    """Navigate to Opportunities"""
    logger.info("Navigating to Opportunities")
    
    # Click App Launcher
    page.locator("button:has-text('App Launcher')").click()
    page.wait_for_timeout(1000)
    
    # Search for Opportunities
    search_box = page.locator("input[placeholder='Search apps and items...']")
    search_box.fill("Opportunities")
    page.wait_for_timeout(1500)
    
    # Click Opportunities option
    page.locator("[role='option']:has-text('Opportunities')").first.click()
    
    # Wait for Opportunities list page
    page.wait_for_url("**/lightning/o/Opportunity/**", timeout=10000)
    logger.info("Navigated to Opportunities list page")


@when('I click New button')
def click_new_button(opportunities_list_page):
    """Click New button to create opportunity"""
    logger.info("Clicking New button")
    opportunities_list_page.click_btn_btn_new()
    logger.info("New Opportunity form opened")


@when(parsers.parse('I enter opportunity name "{opp_name}"'))
def enter_opportunity_name(new_opportunity_page, opp_name):
    """Enter opportunity name"""
    logger.info(f"Entering opportunity name: {opp_name}")
    new_opportunity_page.input_text_tb_tb_opportunity_name(opp_name)


@when(parsers.parse('I select account "{account_name}"'))
def select_account(page, new_opportunity_page, account_name):
    """Select account from searchable combobox"""
    logger.info(f"Selecting account: {account_name}")
    
    # Click Account Name combobox button
    new_opportunity_page.click_btn_btn_account_name_combobox()
    
    # Wait for search input and type slowly to trigger autocomplete
    search_input = page.locator("input[placeholder*='Search Accounts']")
    search_input.wait_for(state="visible", timeout=5000)
    
    # CRITICAL: Type character by character with delay to trigger dropdown
    search_input.click()
    search_input.type(account_name, delay=100)
    
    # Wait for dropdown to populate after typing
    page.wait_for_timeout(1500)
    
    # Wait for and click the matching option
    try:
        account_option = page.locator(f"lightning-base-combobox-item[data-value*='{account_name}']").first
        account_option.wait_for(state="visible", timeout=3000)
    except:
        logger.info("Trying alternative selector for account option")
        account_option = page.locator(f"[role='option']:has-text('{account_name}')").first
        account_option.wait_for(state="visible", timeout=3000)
    
    account_option.click(timeout=5000)
    logger.info(f"Account selected: {account_name}")


@when(parsers.parse('I enter close date "{close_date}"'))
def enter_close_date(new_opportunity_page, close_date):
    """Enter close date"""
    logger.info(f"Entering close date: {close_date}")
    new_opportunity_page.input_text_tb_tb_close_date(close_date)


@when(parsers.parse('I select stage "{stage_value}"'))
def select_stage(page, new_opportunity_page, stage_value):
    """Select stage using keyboard navigation"""
    logger.info(f"Selecting stage: {stage_value}")
    
    # Focus on Stage combobox and use keyboard navigation
    stage_combobox = page.locator("button[aria-label='Stage']")
    stage_combobox.focus()
    
    # Open dropdown with Space key
    page.keyboard.press('Space')
    page.wait_for_timeout(1000)
    
    # Type to search for the stage
    page.keyboard.type(stage_value[:8])  # Type first 8 characters to find it
    page.wait_for_timeout(500)
    
    # Press Enter to select
    page.keyboard.press('Enter')
    logger.info(f"Stage selected: {stage_value}")


@when(parsers.parse('I enter amount "{amount}"'))
def enter_amount(page, new_opportunity_page, amount):
    """Enter amount"""
    logger.info(f"Entering amount: {amount}")
    
    # Scroll to amount field if needed
    amount_field = page.locator("input[name='Amount']")
    amount_field.scroll_into_view_if_needed()
    amount_field.click()
    amount_field.fill(amount)
    logger.info(f"Amount entered: {amount}")


@when(parsers.parse('I select type "{type_value}"'))
def select_type(page, new_opportunity_page, type_value):
    """Select type using keyboard navigation"""
    logger.info(f"Selecting type: {type_value}")
    
    # Focus on Type combobox and use keyboard navigation
    type_combobox = page.locator("button[aria-label='Type']")
    type_combobox.focus()
    
    # Open dropdown
    page.keyboard.press('Space')
    page.wait_for_timeout(1000)
    
    # Type to search for the type
    page.keyboard.type(type_value[:8])  # Type first 8 characters
    page.wait_for_timeout(500)
    
    # Press Enter to select
    page.keyboard.press('Enter')
    logger.info(f"Type selected: {type_value}")


@when(parsers.parse('I enter probability "{probability}"'))
def enter_probability(page, new_opportunity_page, probability):
    """Enter probability"""
    logger.info(f"Entering probability: {probability}")
    
    # Scroll to probability field if needed
    prob_field = page.locator("input[name='Probability']")
    prob_field.scroll_into_view_if_needed()
    prob_field.click()
    prob_field.fill(probability)
    logger.info(f"Probability entered: {probability}")


@when('I click Save')
def click_save(new_opportunity_page, page):
    """Click Save button"""
    logger.info("Clicking Save button")
    new_opportunity_page.click_btn_btn_save()
    
    # Wait for save to complete and navigate to detail page
    page.wait_for_url("**/lightning/r/**", timeout=15000)
    logger.info("Opportunity saved successfully")


@then(parsers.parse('I should see opportunity "{opp_name}" created'))
def verify_opportunity_created(page, opp_name):
    """Verify opportunity is created"""
    logger.info(f"Verifying opportunity created: {opp_name}")
    
    # Verify URL contains opportunity record ID
    assert "/lightning/r/Opportunity/" in page.url, "Not on opportunity detail page"
    assert "/view" in page.url, "Not viewing opportunity"
    
    # Verify page title
    assert opp_name in page.title(), f"Opportunity name '{opp_name}' not in page title"
    
    logger.info(f"Opportunity '{opp_name}' created successfully")


@then(parsers.parse('I should see account name "{account_name}"'))
def verify_account_name(opportunity_detail_page, account_name):
    """Verify account name"""
    logger.info(f"Verifying account name: {account_name}")
    actual_account = opportunity_detail_page.get_text_lb_lb_account_name()
    assert account_name in actual_account, f"Expected account '{account_name}', got '{actual_account}'"
    logger.info(f"Account name verified: {account_name}")


@then(parsers.parse('I should see close date "{close_date}"'))
def verify_close_date(page, close_date):
    """Verify close date"""
    logger.info(f"Verifying close date: {close_date}")
    # Locate close date field value
    close_date_element = page.locator("span:has-text('Close Date') ~ div").first
    actual_date = close_date_element.inner_text()
    assert close_date in actual_date, f"Expected date '{close_date}', got '{actual_date}'"
    logger.info(f"Close date verified: {close_date}")


@then(parsers.parse('I should see stage "{stage_value}"'))
def verify_stage(page, stage_value):
    """Verify stage"""
    logger.info(f"Verifying stage: {stage_value}")
    stage_element = page.locator("span:has-text('Stage') ~ div").first
    actual_stage = stage_element.inner_text()
    assert stage_value in actual_stage, f"Expected stage '{stage_value}', got '{actual_stage}'"
    logger.info(f"Stage verified: {stage_value}")


@then(parsers.parse('I should see amount "{amount}"'))
def verify_amount(page, amount):
    """Verify amount"""
    logger.info(f"Verifying amount: {amount}")
    amount_element = page.locator("span:has-text('Amount') ~ div").first
    actual_amount = amount_element.inner_text()
    # Amount is displayed with currency symbol and formatting
    assert amount in actual_amount.replace(",", ""), f"Expected amount '{amount}', got '{actual_amount}'"
    logger.info(f"Amount verified: {amount}")


@then(parsers.parse('I should see probability "{probability}"'))
def verify_probability(page, probability):
    """Verify probability"""
    logger.info(f"Verifying probability: {probability}")
    prob_element = page.locator("span:has-text('Probability') ~ div").first
    actual_prob = prob_element.inner_text()
    assert probability in actual_prob, f"Expected probability '{probability}%', got '{actual_prob}'"
    logger.info(f"Probability verified: {probability}%")


@then(parsers.parse('I should see type "{type_value}"'))
def verify_type(page, type_value):
    """Verify type"""
    logger.info(f"Verifying type: {type_value}")
    type_element = page.locator("span:has-text('Type') ~ div").first
    actual_type = type_element.inner_text()
    assert type_value in actual_type, f"Expected type '{type_value}', got '{actual_type}'"
    logger.info(f"Type verified: {type_value}")


@when('I delete the opportunity')
def delete_opportunity(page, opportunity_detail_page):
    """Delete the opportunity"""
    logger.info("Deleting the opportunity")
    
    # Click Show more actions button
    opportunity_detail_page.click_btn_btn_show_more_actions()
    page.wait_for_timeout(1000)
    
    # Click Delete menu item
    opportunity_detail_page.click_mnu_mnu_delete_menuitem()
    page.wait_for_timeout(1000)
    
    # Confirm delete
    opportunity_detail_page.click_btn_btn_delete_confirm()
    
    # Wait for deletion and redirect to list page
    page.wait_for_url("**/lightning/o/Opportunity/list**", timeout=10000)
    logger.info("Opportunity deleted successfully")


@then('the opportunity should be deleted successfully')
def verify_opportunity_deleted(page):
    """Verify opportunity is deleted"""
    logger.info("Verifying opportunity is deleted")
    
    # Verify we're back on the opportunities list page
    assert "/lightning/o/Opportunity/list" in page.url, "Not redirected to opportunities list"
    logger.info("Confirmed opportunity deletion - redirected to list page")
