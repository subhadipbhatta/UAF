"""
Test for Creating and Deleting Salesforce Opportunity
"""

import pytest
from collab.core.utils.logger_factory import LoggerFactory
from projects.salesforce_opportunity_mgmt_12.pageobjects.pw_pages.LoginPage import LoginPage
from projects.salesforce_opportunity_mgmt_12.pageobjects.pw_pages.OpportunitiesListPage import OpportunitiesListPage
from projects.salesforce_opportunity_mgmt_12.pageobjects.pw_pages.NewOpportunityPage import NewOpportunityPage
from projects.salesforce_opportunity_mgmt_12.pageobjects.pw_pages.OpportunityDetailPage import OpportunityDetailPage
from datetime import datetime, timedelta

logger = LoggerFactory.get_logger("TEST")


class TestCreateAndDeleteOpportunity:

    def test_create_and_delete_opportunity(self, page, prop):
        """
        Test Scenario:
        1. Login to Salesforce
        2. Navigate to Opportunities
        3. Create a new opportunity with:
           - Name: Edge Communications - Q3 Renewal
           - Account: Edge Communications
           - Close Date: 30 days from today
           - Stage: Proposal/Price Quote
           - Amount: 50000
           - Type: Existing Business
        4. Verify Probability is auto-populated to 75%
        5. Verify opportunity was created successfully
        6. Delete the opportunity
        7. Verify opportunity was deleted successfully
        """
        
        # Step 1: Login to Salesforce
        logger.info("Step 1: Login to Salesforce")
        base_url = prop.common.get("urls", "test.baseURI")
        username = prop.common.get("credentials", "username")
        password = prop.common.get("credentials", "password")
        
        page.goto(base_url)
        page.wait_for_load_state('domcontentloaded')
        
        login_page = LoginPage(page)
        login_page.input_text_tb_tb_username(username)
        login_page.input_text_tb_tb_password(password)
        login_page.click_btn_btn_login()
        page.wait_for_url("**/lightning/**", timeout=30000)
        logger.info("Successfully logged into Salesforce")
        
        # Step 2: Navigate to Opportunities
        logger.info("Step 2: Navigate to Opportunities")
        # Click Search button in navigation
        search_button = page.locator("//button[@aria-label='Search']")
        search_button.click()
        page.wait_for_timeout(1000)
        
        # Type "Opportunities" in search box
        search_input = page.locator("//input[@placeholder='Search apps and items...']")
        search_input.fill("Opportunities")
        page.wait_for_timeout(1500)
        
        # Click on Opportunities option
        opportunities_option = page.locator("//mark[text()='Opportunities']/ancestor::a")
        opportunities_option.first.click()
        page.wait_for_load_state('domcontentloaded')
        logger.info("Successfully navigated to Opportunities")
        
        # Step 3: Create a new opportunity
        logger.info("Step 3: Create a new opportunity")
        opportunities_list = OpportunitiesListPage(page)
        opportunities_list.click_div_div_new()
        page.wait_for_load_state('domcontentloaded')
        logger.info("Opened new opportunity form")
        
        # Fill opportunity details
        opportunity_name = "Edge Communications - Q3 Renewal"
        account_name = "Edge Communications"
        close_date = (datetime.now() + timedelta(days=30)).strftime("%d/%m/%Y")
        stage = "Proposal/Price Quote"
        amount = "50000"
        opp_type = "Existing Business"
        
        new_opportunity = NewOpportunityPage(page)
        
        logger.info(f"Filling opportunity name: {opportunity_name}")
        new_opportunity.input_text_tb_tb_opportunity_name(opportunity_name)
        
        logger.info(f"Selecting account: {account_name}")
        new_opportunity.click_cmb_cmb_account()
        page.wait_for_timeout(500)
        new_opportunity.click_opt_opt_account_value_dynamic(account_name)
        page.wait_for_timeout(1000)
        
        logger.info(f"Setting close date: {close_date}")
        new_opportunity.input_text_tb_tb_close_date(close_date)
        
        logger.info(f"Selecting stage: {stage}")
        new_opportunity.click_cmb_cmb_stage()
        page.wait_for_timeout(500)
        new_opportunity.click_opt_opt_stage_value_dynamic(stage)
        page.wait_for_timeout(1000)
        
        logger.info(f"Setting amount: {amount}")
        new_opportunity.input_text_tb_tb_amount(amount)
        
        logger.info(f"Selecting type: {opp_type}")
        new_opportunity.click_cmb_cmb_type()
        page.wait_for_timeout(500)
        new_opportunity.click_opt_opt_type_value_dynamic(opp_type)
        page.wait_for_timeout(1000)
        
        # Step 4: Verify Probability is auto-populated
        logger.info("Step 4: Verify Probability is auto-populated to 75%")
        probability_value = new_opportunity.get_value_tb_tb_probability()
        assert probability_value == "75", f"Expected probability 75, but got {probability_value}"
        logger.info("Probability verified: 75%")
        
        # Save the opportunity
        logger.info("Saving the opportunity")
        new_opportunity.click_btn_btn_save()
        page.wait_for_load_state('domcontentloaded')
        
        # Step 5: Verify opportunity was created successfully
        logger.info("Step 5: Verify opportunity was created successfully")
        opportunity_detail = OpportunityDetailPage(page)
        
        # Verify the opportunity name on detail page
        assert opportunity_detail.verify_is_element_present_lb_lb_opportunity_name_dynamic(opportunity_name), \
            "Opportunity name not found on detail page"
        logger.info("Opportunity created successfully and detail page loaded")
        
        # Step 6: Delete the opportunity
        logger.info("Step 6: Delete the opportunity")
        opportunity_detail.click_btn_btn_show_more_actions()
        page.wait_for_timeout(500)
        opportunity_detail.click_mnu_mnu_delete()
        page.wait_for_timeout(500)
        opportunity_detail.click_btn_btn_delete_confirm()
        page.wait_for_load_state('domcontentloaded')
        
        # Step 7: Verify opportunity was deleted successfully
        logger.info("Step 7: Verify opportunity was deleted successfully")
        page.wait_for_timeout(2000)  # Wait for toast message
        
        # Check if redirected to opportunities list
        current_url = page.url
        assert "/lightning/o/Opportunity/list" in current_url, \
            f"Expected to be redirected to opportunities list, but current URL is {current_url}"
        logger.info("Opportunity deleted successfully and redirected to opportunities list")
        
        logger.info("Test completed successfully!")
