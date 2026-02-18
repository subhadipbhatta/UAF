from collab.ui.base.base_page_playwright import BasePagePlaywright


class OpportunityDetailPage(BasePagePlaywright):
    lb_lb_opportunity_name_dynamic = "xpath|//span[contains(@class,'custom-truncate')]/lightning-formatted-text[text()='{}']"
    lb_lb_account_name = "xpath|//span[text()='Account Name']/ancestor::force-highlights-details-item//a[@data-refid='recordId']"
    lb_lb_stage = "xpath|//span[text()='Stage']/ancestor::force-highlights-details-item//lightning-formatted-text"
    lb_lb_amount = "xpath|//span[text()='Amount']/ancestor::force-highlights-details-item//lightning-formatted-number"
    lb_lb_close_date = "xpath|//span[text()='Close Date']/ancestor::force-highlights-details-item//lightning-formatted-text"
    btn_btn_show_more_actions = "xpath|//button[@title='Show more actions']"
    mnu_mnu_delete = "xpath|//a[@role='menuitem' and @title='Delete']"
    btn_btn_delete_confirm = "xpath|//button[@title='Delete' and contains(@class,'slds-button')]"
    lb_lb_success_message = "xpath|//span[contains(@class,'toastMessage')]/descendant::div[@part='message']"

    def __init__(self, page):
        super(OpportunityDetailPage, self).__init__(page)

    def get_text_lb_lb_opportunity_name_dynamic(self, opportunity_name):
        # This is the function to perform getText on web element lb_lb_opportunity_name_dynamic
        return self.do.get_text_first(self.lb_lb_opportunity_name_dynamic.format(opportunity_name))

    def get_text_lb_lb_account_name(self):
        # This is the function to perform getText on web element lb_lb_account_name
        return self.do.get_text_first(self.lb_lb_account_name)

    def get_text_lb_lb_stage(self):
        # This is the function to perform getText on web element lb_lb_stage
        return self.do.get_text_first(self.lb_lb_stage)

    def get_text_lb_lb_amount(self):
        # This is the function to perform getText on web element lb_lb_amount
        return self.do.get_text_first(self.lb_lb_amount)

    def get_text_lb_lb_close_date(self):
        # This is the function to perform getText on web element lb_lb_close_date
        return self.do.get_text_first(self.lb_lb_close_date)

    def click_btn_btn_show_more_actions(self):
        # This is the function to perform click on web element btn_btn_show_more_actions
        self.do.click_first(self.btn_btn_show_more_actions)
        return self

    def click_mnu_mnu_delete(self):
        # This is the function to perform click on web element mnu_mnu_delete
        self.do.click_first(self.mnu_mnu_delete)
        return self

    def click_btn_btn_delete_confirm(self):
        # This is the function to perform click on web element btn_btn_delete_confirm
        self.do.click_first(self.btn_btn_delete_confirm)
        return self

    def get_text_lb_lb_success_message(self):
        # This is the function to perform getText on web element lb_lb_success_message
        return self.do.get_text_first(self.lb_lb_success_message)

    def is_text_lb_lb_opportunity_name_dynamic(self, text, opportunity_name):
        # This is the function to perform verifyElementText on web element lb_lb_opportunity_name_dynamic
        # Using first locator chaining
        return self.verify.is_text(self.lb_lb_opportunity_name_dynamic.format(opportunity_name), text)

    def is_present_lb_lb_opportunity_name_dynamic(self, opportunity_name):
        # This is the function to perform verifyIsElementPresent on web element lb_lb_opportunity_name_dynamic
        # Using first locator chaining
        return self.verify.is_present(self.lb_lb_opportunity_name_dynamic.format(opportunity_name))

    def is_text_lb_lb_account_name(self, text):
        # This is the function to perform verifyElementText on web element lb_lb_account_name
        # Using first locator chaining
        return self.verify.is_text(self.lb_lb_account_name, text)

    def is_present_lb_lb_account_name(self):
        # This is the function to perform verifyIsElementPresent on web element lb_lb_account_name
        # Using first locator chaining
        return self.verify.is_present(self.lb_lb_account_name)

    def is_text_lb_lb_stage(self, text):
        # This is the function to perform verifyElementText on web element lb_lb_stage
        # Using first locator chaining
        return self.verify.is_text(self.lb_lb_stage, text)

    def is_present_lb_lb_stage(self):
        # This is the function to perform verifyIsElementPresent on web element lb_lb_stage
        # Using first locator chaining
        return self.verify.is_present(self.lb_lb_stage)

    def is_text_lb_lb_amount(self, text):
        # This is the function to perform verifyElementText on web element lb_lb_amount
        # Using first locator chaining
        return self.verify.is_text(self.lb_lb_amount, text)

    def is_present_lb_lb_amount(self):
        # This is the function to perform verifyIsElementPresent on web element lb_lb_amount
        # Using first locator chaining
        return self.verify.is_present(self.lb_lb_amount)

    def is_text_lb_lb_close_date(self, text):
        # This is the function to perform verifyElementText on web element lb_lb_close_date
        # Using first locator chaining
        return self.verify.is_text(self.lb_lb_close_date, text)

    def is_present_lb_lb_close_date(self):
        # This is the function to perform verifyIsElementPresent on web element lb_lb_close_date
        # Using first locator chaining
        return self.verify.is_present(self.lb_lb_close_date)

    def is_text_lb_lb_success_message(self, text):
        # This is the function to perform verifyElementText on web element lb_lb_success_message
        # Using first locator chaining
        return self.verify.is_text(self.lb_lb_success_message, text)

    def is_present_lb_lb_success_message(self):
        # This is the function to perform verifyIsElementPresent on web element lb_lb_success_message
        # Using first locator chaining
        return self.verify.is_present(self.lb_lb_success_message)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

