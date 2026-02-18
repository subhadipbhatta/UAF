from collab.ui.base.base_page_playwright import BasePagePlaywright


class OpportunityDetailPage(BasePagePlaywright):
    lb_lb_opportunity_name = "xpath|//h1[contains(@class, 'slds-page-header__title')]//span[contains(@class, 'uiOutputText')]"
    lb_lb_account_name = "xpath|//span[text()='Account Name']/ancestor::div[contains(@class, 'slds-form-element')]//a"
    lb_lb_close_date = "xpath|//span[text()='Close Date']/ancestor::div[contains(@class, 'slds-form-element')]//lightning-formatted-text"
    lb_lb_stage = "xpath|//span[text()='Stage']/ancestor::div[contains(@class, 'slds-form-element')]//lightning-formatted-text"
    lb_lb_amount = "xpath|//span[text()='Amount']/ancestor::div[contains(@class, 'slds-form-element')]//lightning-formatted-text"
    lb_lb_probability = "xpath|//span[text()='Probability (%)']/ancestor::div[contains(@class, 'slds-form-element')]//lightning-formatted-text"
    lb_lb_type = "xpath|//span[text()='Type']/ancestor::div[contains(@class, 'slds-form-element')]//lightning-formatted-text"
    btn_btn_edit = "xpath|//button[@name='Edit' or text()='Edit']"
    btn_btn_show_more_actions = "xpath|//button[contains(@class, 'slds-button') and contains(@title, 'more actions')]"
    mnu_mnu_delete = "xpath|//a[@title='Delete' or .//span[text()='Delete']]"
    btn_btn_delete_confirm = "xpath|//button[@title='Delete' or text()='Delete']"
    tab_tab_details = "xpath|//a[@data-tab-name='detailTab' or contains(text(), 'Details')]"
    tab_tab_related = "xpath|//a[@data-tab-name='relatedListsTab' or contains(text(), 'Related')]"

    def __init__(self, page):
        super(OpportunityDetailPage, self).__init__(page)

    def get_text_lb_lb_opportunity_name(self):
        # This is the function to perform getText on web element lb_lb_opportunity_name
        return self.do.get_text_first(self.lb_lb_opportunity_name)

    def get_text_lb_lb_account_name(self):
        # This is the function to perform getText on web element lb_lb_account_name
        return self.do.get_text_first(self.lb_lb_account_name)

    def get_text_lb_lb_close_date(self):
        # This is the function to perform getText on web element lb_lb_close_date
        return self.do.get_text_first(self.lb_lb_close_date)

    def get_text_lb_lb_stage(self):
        # This is the function to perform getText on web element lb_lb_stage
        return self.do.get_text_first(self.lb_lb_stage)

    def get_text_lb_lb_amount(self):
        # This is the function to perform getText on web element lb_lb_amount
        return self.do.get_text_first(self.lb_lb_amount)

    def get_text_lb_lb_probability(self):
        # This is the function to perform getText on web element lb_lb_probability
        return self.do.get_text_first(self.lb_lb_probability)

    def get_text_lb_lb_type(self):
        # This is the function to perform getText on web element lb_lb_type
        return self.do.get_text_first(self.lb_lb_type)

    def click_btn_btn_edit(self):
        # This is the function to perform click on web element btn_btn_edit
        self.do.click_first(self.btn_btn_edit)
        return self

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

    def click_tab_tab_details(self):
        # This is the function to perform click on web element tab_tab_details
        self.do.click_first(self.tab_tab_details)
        return self

    def click_tab_tab_related(self):
        # This is the function to perform click on web element tab_tab_related
        self.do.click_first(self.tab_tab_related)
        return self

    def is_text_lb_lb_opportunity_name(self, text):
        # This is the function to perform verifyElementText on web element lb_lb_opportunity_name
        # Using first locator chaining
        return self.verify.is_text(self.lb_lb_opportunity_name, text)

    def is_text_lb_lb_account_name(self, text):
        # This is the function to perform verifyElementText on web element lb_lb_account_name
        # Using first locator chaining
        return self.verify.is_text(self.lb_lb_account_name, text)

    def is_text_lb_lb_close_date(self, text):
        # This is the function to perform verifyElementText on web element lb_lb_close_date
        # Using first locator chaining
        return self.verify.is_text(self.lb_lb_close_date, text)

    def is_text_lb_lb_stage(self, text):
        # This is the function to perform verifyElementText on web element lb_lb_stage
        # Using first locator chaining
        return self.verify.is_text(self.lb_lb_stage, text)

    def is_text_lb_lb_amount(self, text):
        # This is the function to perform verifyElementText on web element lb_lb_amount
        # Using first locator chaining
        return self.verify.is_text(self.lb_lb_amount, text)

    def is_text_lb_lb_probability(self, text):
        # This is the function to perform verifyElementText on web element lb_lb_probability
        # Using first locator chaining
        return self.verify.is_text(self.lb_lb_probability, text)

    def is_text_lb_lb_type(self, text):
        # This is the function to perform verifyElementText on web element lb_lb_type
        # Using first locator chaining
        return self.verify.is_text(self.lb_lb_type, text)

    def is_present_btn_btn_edit(self):
        # This is the function to perform verifyIsElementPresent on web element btn_btn_edit
        # Using first locator chaining
        return self.verify.is_present(self.btn_btn_edit)

    def is_present_btn_btn_show_more_actions(self):
        # This is the function to perform verifyIsElementPresent on web element btn_btn_show_more_actions
        # Using first locator chaining
        return self.verify.is_present(self.btn_btn_show_more_actions)

    def is_selected_tab_tab_details(self):
        # This is the function to perform verifyIsSelected on web element tab_tab_details
        # Using first locator chaining
        return self.verify.is_selected(self.tab_tab_details)

    def is_selected_tab_tab_related(self):
        # This is the function to perform verifyIsSelected on web element tab_tab_related
        # Using first locator chaining
        return self.verify.is_selected(self.tab_tab_related)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

