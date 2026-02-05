from collab.ui.base.base_page_playwright import BasePagePlaywright


class NewOpportunityPage(BasePagePlaywright):
    tb_tb_opportunity_name = "css_selector|input[name='Name']"
    tb_tb_close_date = "css_selector|input[name='CloseDate']"
    tb_tb_amount = "css_selector|input[name='Amount']"
    tb_tb_probability = "css_selector|input[name='Probability']"
    btn_btn_stage_combobox = "css_selector|button[aria-label='Stage']"
    div_div_stage_listbox = "css_selector|div[role='listbox'][aria-label='Stage']"
    opt_opt_stage_value_dynamic = "css_selector|lightning-base-combobox-item[data-value='{}']"
    btn_btn_account_name_combobox = "css_selector|button[aria-label='Account Name']"
    tb_tb_account_name_search = "css_selector|input[placeholder*='Search Accounts']"
    div_div_account_name_listbox = "css_selector|div[role='listbox'][aria-label='Account Name']"
    opt_opt_account_name_value_dynamic = "css_selector|lightning-base-combobox-item[data-value*='{}']"
    btn_btn_type_combobox = "css_selector|button[aria-label='Type']"
    div_div_type_listbox = "css_selector|div[role='listbox'][aria-label='Type']"
    opt_opt_type_value_dynamic = "css_selector|lightning-base-combobox-item[data-value='{}']"
    btn_btn_save = "css_selector|button[name='SaveEdit']"
    btn_btn_cancel = "css_selector|button[name='CancelEdit']"

    def __init__(self, page):
        super(NewOpportunityPage, self).__init__(page)

    def input_text_tb_tb_opportunity_name(self, text):
        # This is the function to perform setText on web element tb_tb_opportunity_name
        # Using first locator chaining
        self.do.input_text(self.tb_tb_opportunity_name, text)
        return self

    def get_value_tb_tb_opportunity_name(self):
        # This is the function to perform getValue on web element tb_tb_opportunity_name
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_tb_opportunity_name, timeout=30000)
        # Using first locator chaining
        return self.do.get_value(self.tb_tb_opportunity_name)

    def clear_value_tb_tb_opportunity_name(self):
        # This is the function to perform clearText on web element tb_tb_opportunity_name
        # Using first locator chaining
        self.do.clear_value(self.tb_tb_opportunity_name)
        return self

    def input_text_tb_tb_close_date(self, text):
        # This is the function to perform setText on web element tb_tb_close_date
        # Using first locator chaining
        self.do.input_text(self.tb_tb_close_date, text)
        return self

    def get_value_tb_tb_close_date(self):
        # This is the function to perform getValue on web element tb_tb_close_date
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_tb_close_date, timeout=30000)
        # Using first locator chaining
        return self.do.get_value(self.tb_tb_close_date)

    def clear_value_tb_tb_close_date(self):
        # This is the function to perform clearText on web element tb_tb_close_date
        # Using first locator chaining
        self.do.clear_value(self.tb_tb_close_date)
        return self

    def input_text_tb_tb_amount(self, text):
        # This is the function to perform setText on web element tb_tb_amount
        # Using first locator chaining
        self.do.input_text(self.tb_tb_amount, text)
        return self

    def get_value_tb_tb_amount(self):
        # This is the function to perform getValue on web element tb_tb_amount
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_tb_amount, timeout=30000)
        # Using first locator chaining
        return self.do.get_value(self.tb_tb_amount)

    def clear_value_tb_tb_amount(self):
        # This is the function to perform clearText on web element tb_tb_amount
        # Using first locator chaining
        self.do.clear_value(self.tb_tb_amount)
        return self

    def input_text_tb_tb_probability(self, text):
        # This is the function to perform setText on web element tb_tb_probability
        # Using first locator chaining
        self.do.input_text(self.tb_tb_probability, text)
        return self

    def get_value_tb_tb_probability(self):
        # This is the function to perform getValue on web element tb_tb_probability
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_tb_probability, timeout=30000)
        # Using first locator chaining
        return self.do.get_value(self.tb_tb_probability)

    def clear_value_tb_tb_probability(self):
        # This is the function to perform clearText on web element tb_tb_probability
        # Using first locator chaining
        self.do.clear_value(self.tb_tb_probability)
        return self

    def click_btn_btn_stage_combobox(self):
        # This is the function to perform click on web element btn_btn_stage_combobox
        self.do.click_first(self.btn_btn_stage_combobox)
        return self

    def get_text_div_div_stage_listbox(self):
        # This is the function to perform getText on web element div_div_stage_listbox
        # Wait for element to be visible
        self.do.wait_for_visible(self.div_div_stage_listbox, timeout=5000)
        return self.do.get_text_first(self.div_div_stage_listbox)

    def click_opt_opt_stage_value_dynamic(self, stage_value):
        # This is the function to perform click on web element opt_opt_stage_value_dynamic
        self.do.click_first(self.opt_opt_stage_value_dynamic.format(stage_value))
        return self

    def click_btn_btn_account_name_combobox(self):
        # This is the function to perform click on web element btn_btn_account_name_combobox
        self.do.click_first(self.btn_btn_account_name_combobox)
        return self

    def input_text_tb_tb_account_name_search(self, text):
        # This is the function to perform setText on web element tb_tb_account_name_search
        # Using first locator chaining
        self.do.input_text(self.tb_tb_account_name_search, text)
        return self

    def clear_value_tb_tb_account_name_search(self):
        # This is the function to perform clearText on web element tb_tb_account_name_search
        # Using first locator chaining
        self.do.clear_value(self.tb_tb_account_name_search)
        return self

    def get_text_div_div_account_name_listbox(self):
        # This is the function to perform getText on web element div_div_account_name_listbox
        # Wait for element to be visible
        self.do.wait_for_visible(self.div_div_account_name_listbox, timeout=5000)
        return self.do.get_text_first(self.div_div_account_name_listbox)

    def click_opt_opt_account_name_value_dynamic(self, account_name):
        # This is the function to perform click on web element opt_opt_account_name_value_dynamic
        self.do.click_first(self.opt_opt_account_name_value_dynamic.format(account_name))
        return self

    def click_btn_btn_type_combobox(self):
        # This is the function to perform click on web element btn_btn_type_combobox
        self.do.click_first(self.btn_btn_type_combobox)
        return self

    def get_text_div_div_type_listbox(self):
        # This is the function to perform getText on web element div_div_type_listbox
        # Wait for element to be visible
        self.do.wait_for_visible(self.div_div_type_listbox, timeout=5000)
        return self.do.get_text_first(self.div_div_type_listbox)

    def click_opt_opt_type_value_dynamic(self, type_value):
        # This is the function to perform click on web element opt_opt_type_value_dynamic
        self.do.click_first(self.opt_opt_type_value_dynamic.format(type_value))
        return self

    def click_btn_btn_save(self):
        # This is the function to perform click on web element btn_btn_save
        self.do.click_first(self.btn_btn_save)
        return self

    def click_btn_btn_cancel(self):
        # This is the function to perform click on web element btn_btn_cancel
        self.do.click_first(self.btn_btn_cancel)
        return self

    def is_present_tb_tb_opportunity_name(self):
        # This is the function to perform verifyIsElementPresent on web element tb_tb_opportunity_name
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_tb_opportunity_name, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.tb_tb_opportunity_name)

    def is_present_tb_tb_close_date(self):
        # This is the function to perform verifyIsElementPresent on web element tb_tb_close_date
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_tb_close_date, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.tb_tb_close_date)

    def is_present_tb_tb_amount(self):
        # This is the function to perform verifyIsElementPresent on web element tb_tb_amount
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_tb_amount, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.tb_tb_amount)

    def is_present_tb_tb_probability(self):
        # This is the function to perform verifyIsElementPresent on web element tb_tb_probability
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_tb_probability, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.tb_tb_probability)

    def is_present_btn_btn_stage_combobox(self):
        # This is the function to perform verifyIsElementPresent on web element btn_btn_stage_combobox
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_btn_stage_combobox, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_btn_stage_combobox)

    def is_present_div_div_stage_listbox(self):
        # This is the function to perform verifyIsElementPresent on web element div_div_stage_listbox
        # Wait for element to be visible
        self.do.wait_for_visible(self.div_div_stage_listbox, timeout=5000)
        # Using first locator chaining
        return self.verify.is_present(self.div_div_stage_listbox)

    def is_present_opt_opt_stage_value_dynamic(self, stage_value):
        # This is the function to perform verifyIsElementPresent on web element opt_opt_stage_value_dynamic
        # Wait for element to be visible
        self.do.wait_for_visible(self.opt_opt_stage_value_dynamic.format(stage_value), timeout=5000)
        # Using first locator chaining
        return self.verify.is_present(self.opt_opt_stage_value_dynamic.format(stage_value))

    def is_present_btn_btn_account_name_combobox(self):
        # This is the function to perform verifyIsElementPresent on web element btn_btn_account_name_combobox
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_btn_account_name_combobox, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_btn_account_name_combobox)

    def is_present_tb_tb_account_name_search(self):
        # This is the function to perform verifyIsElementPresent on web element tb_tb_account_name_search
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_tb_account_name_search, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.tb_tb_account_name_search)

    def is_present_div_div_account_name_listbox(self):
        # This is the function to perform verifyIsElementPresent on web element div_div_account_name_listbox
        # Wait for element to be visible
        self.do.wait_for_visible(self.div_div_account_name_listbox, timeout=5000)
        # Using first locator chaining
        return self.verify.is_present(self.div_div_account_name_listbox)

    def is_present_opt_opt_account_name_value_dynamic(self, account_name):
        # This is the function to perform verifyIsElementPresent on web element opt_opt_account_name_value_dynamic
        # Wait for element to be visible
        self.do.wait_for_visible(self.opt_opt_account_name_value_dynamic.format(account_name), timeout=5000)
        # Using first locator chaining
        return self.verify.is_present(self.opt_opt_account_name_value_dynamic.format(account_name))

    def is_present_btn_btn_type_combobox(self):
        # This is the function to perform verifyIsElementPresent on web element btn_btn_type_combobox
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_btn_type_combobox, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_btn_type_combobox)

    def is_present_div_div_type_listbox(self):
        # This is the function to perform verifyIsElementPresent on web element div_div_type_listbox
        # Wait for element to be visible
        self.do.wait_for_visible(self.div_div_type_listbox, timeout=5000)
        # Using first locator chaining
        return self.verify.is_present(self.div_div_type_listbox)

    def is_present_opt_opt_type_value_dynamic(self, type_value):
        # This is the function to perform verifyIsElementPresent on web element opt_opt_type_value_dynamic
        # Wait for element to be visible
        self.do.wait_for_visible(self.opt_opt_type_value_dynamic.format(type_value), timeout=5000)
        # Using first locator chaining
        return self.verify.is_present(self.opt_opt_type_value_dynamic.format(type_value))

    def is_present_btn_btn_save(self):
        # This is the function to perform verifyIsElementPresent on web element btn_btn_save
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_btn_save, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_btn_save)

    def is_present_btn_btn_cancel(self):
        # This is the function to perform verifyIsElementPresent on web element btn_btn_cancel
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_btn_cancel, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_btn_cancel)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

