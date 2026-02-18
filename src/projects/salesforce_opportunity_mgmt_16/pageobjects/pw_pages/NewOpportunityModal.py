from collab.ui.base.base_page_playwright import BasePagePlaywright


class NewOpportunityModal(BasePagePlaywright):
    tb_tb_opportunity_name = "xpath|//input[@name='Name']"
    cmb_cmb_account = "xpath|//input[contains(@placeholder, 'Search Accounts')]"
    tb_tb_account_search = "xpath|//input[contains(@placeholder, 'Search Accounts')]"
    opt_opt_account_value_dynamic = "xpath|//lightning-base-combobox-item[contains(@data-value, '{}')]//span[@class='slds-truncate'] | //span[@title='{}']"
    tb_tb_close_date = "xpath|//input[@name='CloseDate']"
    cmb_cmb_stage = "xpath|//button[@name='StageName' or contains(@aria-label, 'Stage')]"
    opt_opt_stage_value_dynamic = "xpath|//lightning-base-combobox-item[@data-value='{}']//span | //span[@title='{}']"
    tb_tb_amount = "xpath|//input[@name='Amount']"
    cmb_cmb_type = "xpath|//button[@name='Type' or contains(@aria-label, 'Type')]"
    opt_opt_type_value_dynamic = "xpath|//lightning-base-combobox-item[@data-value='{}']//span | //span[@title='{}']"
    tb_tb_probability = "xpath|//input[@name='Probability']"
    btn_btn_save = "xpath|//button[@name='SaveEdit'] | //button[text()='Save']"
    btn_btn_cancel = "xpath|//button[@name='CancelEdit'] | //button[text()='Cancel']"

    def __init__(self, page):
        super(NewOpportunityModal, self).__init__(page)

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

    def input_text_tb_tb_account_search(self, text):
        # This is the function to perform setText on web element tb_tb_account_search
        # Using first locator chaining
        self.do.input_text(self.tb_tb_account_search, text)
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

    def click_opt_opt_type_value_dynamic(self, type_value):
        # This is the function to perform click on web element opt_opt_type_value_dynamic
        self.do.click_first(self.opt_opt_type_value_dynamic.format(type_value))
        return self

    def input_text_tb_tb_probability(self, text):
        # This is the function to perform setText on web element tb_tb_probability
        # Using first locator chaining
        self.do.input_text(self.tb_tb_probability, text)
        return self

    def get_value_tb_tb_probability(self):
        # This is the function to perform getValue on web element tb_tb_probability
        # Using first locator chaining
        return self.do.get_value(self.tb_tb_probability)

    def clear_value_tb_tb_probability(self):
        # This is the function to perform clearText on web element tb_tb_probability
        # Using first locator chaining
        self.do.clear_value(self.tb_tb_probability)
        return self

    def click_btn_btn_save(self):
        # This is the function to perform click on web element btn_btn_save
        self.do.click_first(self.btn_btn_save)
        return self

    def click_btn_btn_cancel(self):
        # This is the function to perform click on web element btn_btn_cancel
        self.do.click_first(self.btn_btn_cancel)
        return self

    def is_value_tb_tb_opportunity_name(self, value):
        # This is the function to perform verifyElementValue on web element tb_tb_opportunity_name
        # Using first locator chaining
        return self.verify.is_value(self.tb_tb_opportunity_name, value)

    def is_value_tb_tb_close_date(self, value):
        # This is the function to perform verifyElementValue on web element tb_tb_close_date
        # Using first locator chaining
        return self.verify.is_value(self.tb_tb_close_date, value)

    def is_value_tb_tb_amount(self, value):
        # This is the function to perform verifyElementValue on web element tb_tb_amount
        # Using first locator chaining
        return self.verify.is_value(self.tb_tb_amount, value)

    def is_value_tb_tb_probability(self, value):
        # This is the function to perform verifyElementValue on web element tb_tb_probability
        # Using first locator chaining
        return self.verify.is_value(self.tb_tb_probability, value)

    def is_present_btn_btn_save(self):
        # This is the function to perform verifyIsElementPresent on web element btn_btn_save
        # Using first locator chaining
        return self.verify.is_present(self.btn_btn_save)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

