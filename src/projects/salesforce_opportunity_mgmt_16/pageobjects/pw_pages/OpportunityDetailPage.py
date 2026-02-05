from collab.ui.base.base_page_playwright import BasePagePlaywright


class OpportunityDetailPage(BasePagePlaywright):
    lb_heading_opportunity_name = "css_selector|h1:has-text('Opportunity')"
    btn_btn_show_more_actions = "xpath|//button[.//span[contains(@class, 'slds-assistive-text') and contains(normalize-space(.), 'Show more actions')]]"
    mnu_mnu_delete_menuitem = "xpath|//a[.//span[normalize-space()='Delete'] and @role='menuitem']"
    btn_btn_delete_confirm = "css_selector|button[title='Delete']"
    lb_lb_account_name = "css_selector|p:has-text('Account Name') + p a"
    lb_lb_close_date = "css_selector|span:has-text('Close Date') ~ div"
    lb_lb_stage = "css_selector|span:has-text('Stage') ~ div"
    lb_lb_amount = "css_selector|span:has-text('Amount') ~ div"
    lb_lb_probability = "css_selector|span:has-text('Probability') ~ div"
    lb_lb_type = "css_selector|span:has-text('Type') ~ div"

    def __init__(self, page):
        super(OpportunityDetailPage, self).__init__(page)

    def get_text_lb_heading_opportunity_name(self):
        # This is the function to perform getText on web element lb_heading_opportunity_name
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_heading_opportunity_name, timeout=30000)
        return self.do.get_text_first(self.lb_heading_opportunity_name)

    def click_btn_btn_show_more_actions(self):
        # This is the function to perform click on web element btn_btn_show_more_actions
        self.do.click_first(self.btn_btn_show_more_actions)
        return self

    def click_mnu_mnu_delete_menuitem(self):
        # This is the function to perform click on web element mnu_mnu_delete_menuitem
        self.do.click_first(self.mnu_mnu_delete_menuitem)
        return self

    def click_btn_btn_delete_confirm(self):
        # This is the function to perform click on web element btn_btn_delete_confirm
        self.do.click_first(self.btn_btn_delete_confirm)
        return self

    def get_text_lb_lb_account_name(self):
        # This is the function to perform getText on web element lb_lb_account_name
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_lb_account_name, timeout=30000)
        return self.do.get_text_first(self.lb_lb_account_name)

    def get_text_lb_lb_close_date(self):
        # This is the function to perform getText on web element lb_lb_close_date
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_lb_close_date, timeout=30000)
        return self.do.get_text_first(self.lb_lb_close_date)

    def get_text_lb_lb_stage(self):
        # This is the function to perform getText on web element lb_lb_stage
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_lb_stage, timeout=30000)
        return self.do.get_text_first(self.lb_lb_stage)

    def get_text_lb_lb_amount(self):
        # This is the function to perform getText on web element lb_lb_amount
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_lb_amount, timeout=30000)
        return self.do.get_text_first(self.lb_lb_amount)

    def get_text_lb_lb_probability(self):
        # This is the function to perform getText on web element lb_lb_probability
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_lb_probability, timeout=30000)
        return self.do.get_text_first(self.lb_lb_probability)

    def get_text_lb_lb_type(self):
        # This is the function to perform getText on web element lb_lb_type
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_lb_type, timeout=30000)
        return self.do.get_text_first(self.lb_lb_type)

    def is_present_lb_heading_opportunity_name(self):
        # This is the function to perform verifyIsElementPresent on web element lb_heading_opportunity_name
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_heading_opportunity_name, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.lb_heading_opportunity_name)

    def is_present_btn_btn_show_more_actions(self):
        # This is the function to perform verifyIsElementPresent on web element btn_btn_show_more_actions
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_btn_show_more_actions, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_btn_show_more_actions)

    def is_present_mnu_mnu_delete_menuitem(self):
        # This is the function to perform verifyIsElementPresent on web element mnu_mnu_delete_menuitem
        # Wait for element to be visible
        self.do.wait_for_visible(self.mnu_mnu_delete_menuitem, timeout=5000)
        # Using first locator chaining
        return self.verify.is_present(self.mnu_mnu_delete_menuitem)

    def is_present_btn_btn_delete_confirm(self):
        # This is the function to perform verifyIsElementPresent on web element btn_btn_delete_confirm
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_btn_delete_confirm, timeout=5000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_btn_delete_confirm)

    def is_present_lb_lb_account_name(self):
        # This is the function to perform verifyIsElementPresent on web element lb_lb_account_name
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_lb_account_name, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.lb_lb_account_name)

    def is_present_lb_lb_close_date(self):
        # This is the function to perform verifyIsElementPresent on web element lb_lb_close_date
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_lb_close_date, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.lb_lb_close_date)

    def is_present_lb_lb_stage(self):
        # This is the function to perform verifyIsElementPresent on web element lb_lb_stage
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_lb_stage, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.lb_lb_stage)

    def is_present_lb_lb_amount(self):
        # This is the function to perform verifyIsElementPresent on web element lb_lb_amount
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_lb_amount, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.lb_lb_amount)

    def is_present_lb_lb_probability(self):
        # This is the function to perform verifyIsElementPresent on web element lb_lb_probability
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_lb_probability, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.lb_lb_probability)

    def is_present_lb_lb_type(self):
        # This is the function to perform verifyIsElementPresent on web element lb_lb_type
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_lb_type, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.lb_lb_type)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

