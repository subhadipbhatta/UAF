from collab.ui.base.base_page_playwright import BasePagePlaywright


class NewOpportunityPage(BasePagePlaywright):
    tb_tb_opportunity_name = "xpath|//label[text()='Opportunity Name']/ancestor::lightning-input//input"
    cmb_cmb_account = "xpath|//label[text()='Account Name']/ancestor::lightning-grouped-combobox//input[@role='combobox']"
    opt_opt_account_value_dynamic = "xpath|//lightning-base-combobox-item[@data-value='{}']//span[@class='slds-truncate']"
    tb_tb_close_date = "xpath|//label[text()='Close Date']/ancestor::lightning-input//input"
    cmb_cmb_stage = "xpath|//label[text()='Stage']/ancestor::lightning-combobox//button[@aria-label='Stage']"
    opt_opt_stage_value_dynamic = "xpath|//lightning-base-combobox-item[@data-value='{}']//span[@class='slds-truncate']"
    tb_tb_amount = "xpath|//label[contains(text(),'Amount')]/ancestor::lightning-input//input"
    cmb_cmb_type = "xpath|//label[text()='Type']/ancestor::lightning-combobox//button[@aria-label='Type']"
    opt_opt_type_value_dynamic = "xpath|//lightning-base-combobox-item[@data-value='{}']//span[@class='slds-truncate']"
    tb_tb_probability = "xpath|//label[contains(text(),'Probability')]/ancestor::lightning-input//input"
    btn_btn_save = "xpath|//button[@name='SaveEdit']"
    btn_btn_cancel = "xpath|//button[@name='CancelEdit']"

    def __init__(self, page):
        super(NewOpportunityPage, self).__init__(page)

    def input_text_tb_tb_opportunity_name(self, text):
        # This is the function to perform setText on web element tb_tb_opportunity_name
        # Using first locator chaining
        self.do.input_text(self.tb_tb_opportunity_name, text)
        return self

    def get_value_tb_tb_opportunity_name(self):
        # This is the function to perform getValue on web element tb_tb_opportunity_name
        # Using first locator chaining
        return self.do.get_value(self.tb_tb_opportunity_name)

    def clear_value_tb_tb_opportunity_name(self):
        # This is the function to perform clearText on web element tb_tb_opportunity_name
        # Using first locator chaining
        self.do.clear_value(self.tb_tb_opportunity_name)
        return self

    def click_cmb_cmb_account(self):
        # This is the function to perform click on web element cmb_cmb_account
        self.do.click_first(self.cmb_cmb_account)
        return self

    def type_and_select_cmb_cmb_account(self, text):
        # This is the function to perform typeAndSelect on web element cmb_cmb_account
        # Using first locator chaining
        self.do.type_and_select(self.cmb_cmb_account, text)
        return self

    def click_opt_opt_account_value_dynamic(self, account_name):
        # This is the function to perform click on web element opt_opt_account_value_dynamic
        self.do.click_first(self.opt_opt_account_value_dynamic.format(account_name))
        return self

    def input_text_tb_tb_close_date(self, text):
        # This is the function to perform setText on web element tb_tb_close_date
        # Using first locator chaining
        self.do.input_text(self.tb_tb_close_date, text)
        return self

    def get_value_tb_tb_close_date(self):
        # This is the function to perform getValue on web element tb_tb_close_date
        # Using first locator chaining
        return self.do.get_value(self.tb_tb_close_date)

    def clear_value_tb_tb_close_date(self):
        # This is the function to perform clearText on web element tb_tb_close_date
        # Using first locator chaining
        self.do.clear_value(self.tb_tb_close_date)
        return self

    def click_cmb_cmb_stage(self):
        # This is the function to perform click on web element cmb_cmb_stage
        self.do.click_first(self.cmb_cmb_stage)
        return self

    def select_option_by_click_cmb_cmb_stage(self):
        # This is the function to perform selectOption on web element cmb_cmb_stage
        # Using first locator chaining
        self.do.select_option_by_click(self.cmb_cmb_stage)
        return self

    def click_opt_opt_stage_value_dynamic(self, stage_value):
        # This is the function to perform click on web element opt_opt_stage_value_dynamic
        self.do.click_first(self.opt_opt_stage_value_dynamic.format(stage_value))
        return self

    def input_text_tb_tb_amount(self, text):
        # This is the function to perform setText on web element tb_tb_amount
        # Using first locator chaining
        self.do.input_text(self.tb_tb_amount, text)
        return self

    def get_value_tb_tb_amount(self):
        # This is the function to perform getValue on web element tb_tb_amount
        # Using first locator chaining
        return self.do.get_value(self.tb_tb_amount)

    def clear_value_tb_tb_amount(self):
        # This is the function to perform clearText on web element tb_tb_amount
        # Using first locator chaining
        self.do.clear_value(self.tb_tb_amount)
        return self

    def click_cmb_cmb_type(self):
        # This is the function to perform click on web element cmb_cmb_type
        self.do.click_first(self.cmb_cmb_type)
        return self

    def select_option_by_click_cmb_cmb_type(self):
        # This is the function to perform selectOption on web element cmb_cmb_type
        # Using first locator chaining
        self.do.select_option_by_click(self.cmb_cmb_type)
        return self

    def click_opt_opt_type_value_dynamic(self, type_value):
        # This is the function to perform click on web element opt_opt_type_value_dynamic
        self.do.click_first(self.opt_opt_type_value_dynamic.format(type_value))
        return self

    def get_value_tb_tb_probability(self):
        # This is the function to perform getValue on web element tb_tb_probability
        # Using first locator chaining
        return self.do.get_value(self.tb_tb_probability)

    def click_btn_btn_save(self):
        # This is the function to perform click on web element btn_btn_save
        self.do.click_first(self.btn_btn_save)
        return self

    def click_btn_btn_cancel(self):
        # This is the function to perform click on web element btn_btn_cancel
        self.do.click_first(self.btn_btn_cancel)
        return self

    def is_value_tb_tb_probability(self, value):
        # This is the function to perform verifyElementValue on web element tb_tb_probability
        # Using first locator chaining
        return self.verify.is_value(self.tb_tb_probability, value)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

