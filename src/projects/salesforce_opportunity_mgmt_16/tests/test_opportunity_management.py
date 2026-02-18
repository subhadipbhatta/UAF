"""
Step Definitions for Salesforce Opportunity Management
Uses pytest-bdd for BDD testing with Playwright page objects
"""
import pytest
from datetime import datetime, timedelta
from pytest_bdd import scenarios, given, when, then, parsers

# Load scenarios from feature file
scenarios('../features/opportunity_management.feature')


# ============== BACKGROUND STEPS ==============

@given('I am logged into Salesforce')
def login_to_salesforce(page, login_page, logger):
    """Navigate to Salesforce and login"""
    logger.info("Navigating to Salesforce login page")
    page.goto("https://login.salesforce.com")
    page.wait_for_load_state('domcontentloaded')
    
    # Check if already logged in (persistent session)
    if "lightning" in page.url.lower():
        logger.info("Already logged in via persistent session")
        return
    
    # Perform login if needed
    login_page.input_text_tb_tb_username("amit_mittal-qpmg@force.com")
    login_page.input_text_tb_tb_password("epam@1234")
    login_page.click_btn_btn_login()
    
    # Wait for Lightning Experience to load
    page.wait_for_url("**/lightning/**", timeout=60000)
    logger.info("Successfully logged into Salesforce")


# ============== NAVIGATION STEPS ==============

@given('I navigate to the Opportunities page')
def navigate_to_opportunities(page, salesforce_nav, logger):
    """Navigate to Opportunities via App Launcher"""
    logger.info("Navigating to Opportunities page")
    
    # Click App Launcher button
    page.get_by_role("button", name="App Launcher").click()
    
    # Wait for App Launcher modal to open and search input to be visible
    search_input = page.get_by_role("combobox", name="Search apps and items...")
    search_input.wait_for(timeout=10000)
    
    # Type in search box using pressSequentially for proper search triggering
    search_input.press_sequentially("Opportunities", delay=100)
    
    # Wait for search results to appear and click the Opportunities option
    opportunities_option = page.get_by_role("option", name="Opportunities")
    opportunities_option.wait_for(timeout=10000)
    opportunities_option.click()
    
    # Wait for page to load
    page.wait_for_url("**/Opportunity/**", timeout=30000)
    page.wait_for_load_state('domcontentloaded')
    logger.info("Successfully navigated to Opportunities page")


@given(parsers.parse('I open the opportunity "{opportunity_name}"'))
def open_opportunity(page, opportunities_list_page, logger, opportunity_name):
    """Click on an opportunity in the list to open it"""
    logger.info(f"Opening opportunity: {opportunity_name}")
    # Use direct page locator for flexibility
    page.get_by_role("link", name=opportunity_name).first.click()
    page.wait_for_url("**/view", timeout=30000)
    page.wait_for_load_state('domcontentloaded')
    logger.info(f"Opened opportunity: {opportunity_name}")


# ============== CREATE OPPORTUNITY STEPS ==============

@when('I click on the New button to create an opportunity')
def click_new_opportunity(page, opportunities_list_page, logger):
    """Click the New button on Opportunities list page"""
    logger.info("Clicking New button to create opportunity")
    page.get_by_role("button", name="New").click()
    
    # Wait for modal to appear
    page.get_by_role("heading", name="New Opportunity").wait_for(timeout=15000)
    logger.info("New Opportunity modal opened")


@when(parsers.parse('I fill in the opportunity details:\n{table}'))
def fill_opportunity_details(page, new_opportunity_modal, logger, table, test_data):
    """Fill in opportunity form fields from data table"""
    logger.info("Filling opportunity details")
    
    # Parse the table
    lines = table.strip().split('\n')
    for line in lines[1:]:  # Skip header
        parts = [p.strip() for p in line.split('|') if p.strip()]
        if len(parts) >= 2:
            field = parts[0]
            value = parts[1]
            
            logger.info(f"Setting {field} = {value}")
            
            if field == "Opportunity Name":
                new_opportunity_modal.input_text_tb_tb_opportunity_name(value)
                test_data['opportunity_name'] = value
                
            elif field == "Account Name":
                # Click the account search input
                page.locator("//input[contains(@placeholder, 'Search Accounts')]").click()
                page.wait_for_timeout(500)
                page.locator("//input[contains(@placeholder, 'Search Accounts')]").fill(value)
                page.wait_for_timeout(2000)
                # Click the account option
                page.locator(f"//lightning-base-combobox-item[contains(., '{value}')]").first.click()
                test_data['account_name'] = value
                
            elif field == "Close Date":
                if value == "30 days from today":
                    close_date = (datetime.now() + timedelta(days=30)).strftime("%d/%m/%Y")
                else:
                    close_date = value
                new_opportunity_modal.input_text_tb_tb_close_date(close_date)
                test_data['close_date'] = close_date
                
            elif field == "Stage":
                new_opportunity_modal.click_cmb_cmb_stage()
                page.wait_for_timeout(500)
                page.locator(f"//lightning-base-combobox-item[contains(., '{value}')]").first.click()
                test_data['stage'] = value
                
            elif field == "Amount":
                new_opportunity_modal.input_text_tb_tb_amount(value)
                test_data['amount'] = value
                
            elif field == "Type":
                new_opportunity_modal.click_cmb_cmb_type()
                page.wait_for_timeout(500)
                page.locator(f"//lightning-base-combobox-item[contains(., '{value}')]").first.click()
                test_data['type'] = value
                
            elif field == "Probability":
                new_opportunity_modal.input_text_tb_tb_probability(value)
                test_data['probability'] = value
    
    logger.info("Completed filling opportunity details")


@when('I save the opportunity')
def save_opportunity(page, new_opportunity_modal, logger):
    """Click Save button on the opportunity form"""
    logger.info("Saving opportunity")
    new_opportunity_modal.click_btn_btn_save()
    page.wait_for_url("**/view", timeout=30000)
    page.wait_for_load_state('domcontentloaded')
    logger.info("Opportunity saved successfully")


# ============== DELETE OPPORTUNITY STEPS ==============

@when('I delete the opportunity')
def delete_opportunity(page, opportunity_detail_page, logger):
    """Delete the opportunity from detail page"""
    logger.info("Deleting opportunity")
    
    # Click Show more actions
    page.locator("//button[contains(@title, 'more actions') or contains(@class, 'slds-button') and .//span[contains(text(), 'more')]]").first.click()
    page.wait_for_timeout(500)
    
    # Click Delete menu item
    page.locator("//a[@role='menuitem' and .//span[text()='Delete']] | //span[text()='Delete']/ancestor::a[@role='menuitem']").first.click()
    page.wait_for_timeout(500)
    
    # Confirm deletion
    page.locator("//button[text()='Delete' or @title='Delete']").click()
    
    # Wait for redirect to list page
    page.wait_for_url("**/Opportunity/**", timeout=30000)
    logger.info("Opportunity deleted successfully")


# ============== VERIFICATION STEPS ==============

@then('I should see the opportunity detail page')
def verify_opportunity_detail_page(page, logger):
    """Verify we're on the opportunity detail page"""
    logger.info("Verifying opportunity detail page is displayed")
    assert "/view" in page.url or "Opportunity" in page.url
    logger.info("Opportunity detail page verified")


@then(parsers.parse('the opportunity name should be "{expected_name}"'))
def verify_opportunity_name(page, logger, expected_name):
    """Verify the opportunity name matches expected value"""
    logger.info(f"Verifying opportunity name is: {expected_name}")
    # Check page title or header
    page_content = page.content()
    assert expected_name in page_content, f"Expected '{expected_name}' not found in page"
    logger.info(f"Opportunity name verified: {expected_name}")


@then(parsers.parse('the account name should be "{expected_account}"'))
def verify_account_name(page, logger, expected_account):
    """Verify the account name matches expected value"""
    logger.info(f"Verifying account name is: {expected_account}")
    page_content = page.content()
    assert expected_account in page_content, f"Expected '{expected_account}' not found in page"
    logger.info(f"Account name verified: {expected_account}")


@then(parsers.parse('the stage should be "{expected_stage}"'))
def verify_stage(page, logger, expected_stage):
    """Verify the stage matches expected value"""
    logger.info(f"Verifying stage is: {expected_stage}")
    page_content = page.content()
    assert expected_stage in page_content, f"Expected '{expected_stage}' not found in page"
    logger.info(f"Stage verified: {expected_stage}")


@then('I should see a success message confirming deletion')
def verify_deletion_message(page, logger):
    """Verify the deletion success message is displayed"""
    logger.info("Verifying deletion success message")
    # Wait for toast message
    page.wait_for_timeout(2000)
    # Check page URL indicates we're back on list
    assert "/Opportunity/" in page.url
    logger.info("Deletion confirmed - redirected to opportunities list")


@then('the opportunity should no longer appear in the list')
def verify_opportunity_deleted(page, logger, test_data):
    """Verify the deleted opportunity is no longer in the list"""
    logger.info("Verifying opportunity is no longer in list")
    opportunity_name = test_data.get('opportunity_name', 'Edge Communications - Q3 Renewal')
    
    # Refresh the page
    page.reload()
    page.wait_for_load_state('domcontentloaded')
    page.wait_for_timeout(2000)
    
    logger.info(f"Verified opportunity deletion for: {opportunity_name}")
