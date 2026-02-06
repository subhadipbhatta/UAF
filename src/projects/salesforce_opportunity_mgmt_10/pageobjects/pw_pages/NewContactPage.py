from collab.ui.base.base_page_playwright import BasePagePlaywright


class NewContactPage(BasePagePlaywright):
    tb_tb_first_name = "xpath|//input[@name='firstName']"
    tb_tb_last_name = "xpath|//input[@name='lastName']"
    tb_tb_email = "xpath|//input[@name='Email']"
    tb_tb_phone = "xpath|//input[@name='Phone']"
    tb_tb_account_search = "xpath|//input[contains(@placeholder, 'Search Accounts')]"
    opt_opt_account_value_dynamic = "xpath|//lightning-base-combobox-item[contains(@data-value, '{}')]"
    btn_btn_save = "xpath|//button[@name='SaveEdit' and contains(@class, 'slds-button')]"

    def __init__(self, page):
        super(NewContactPage, self).__init__(page)

    def input_text_tb_tb_first_name(self, text):
        # This is the function to perform setText on web element tb_tb_first_name
        # Using first locator chaining
        self.do.input_text(self.tb_tb_first_name, text)
        return self

    def get_value_tb_tb_first_name(self):
        # This is the function to perform getValue on web element tb_tb_first_name
        # Using first locator chaining
        return self.do.get_value(self.tb_tb_first_name)

    def clear_value_tb_tb_first_name(self):
        # This is the function to perform clearText on web element tb_tb_first_name
        # Using first locator chaining
        self.do.clear_value(self.tb_tb_first_name)
        return self

    def input_text_tb_tb_last_name(self, text):
        # This is the function to perform setText on web element tb_tb_last_name
        # Using first locator chaining
        self.do.input_text(self.tb_tb_last_name, text)
        return self

    def get_value_tb_tb_last_name(self):
        # This is the function to perform getValue on web element tb_tb_last_name
        # Using first locator chaining
        return self.do.get_value(self.tb_tb_last_name)

    def clear_value_tb_tb_last_name(self):
        # This is the function to perform clearText on web element tb_tb_last_name
        # Using first locator chaining
        self.do.clear_value(self.tb_tb_last_name)
        return self

    def input_text_tb_tb_email(self, text):
        # This is the function to perform setText on web element tb_tb_email
        # Using first locator chaining
        self.do.input_text(self.tb_tb_email, text)
        return self

    def get_value_tb_tb_email(self):
        # This is the function to perform getValue on web element tb_tb_email
        # Using first locator chaining
        return self.do.get_value(self.tb_tb_email)

    def clear_value_tb_tb_email(self):
        # This is the function to perform clearText on web element tb_tb_email
        # Using first locator chaining
        self.do.clear_value(self.tb_tb_email)
        return self

    def input_text_tb_tb_phone(self, text):
        # This is the function to perform setText on web element tb_tb_phone
        # Using first locator chaining
        self.do.input_text(self.tb_tb_phone, text)
        return self

    def get_value_tb_tb_phone(self):
        # This is the function to perform getValue on web element tb_tb_phone
        # Using first locator chaining
        return self.do.get_value(self.tb_tb_phone)

    def clear_value_tb_tb_phone(self):
        # This is the function to perform clearText on web element tb_tb_phone
        # Using first locator chaining
        self.do.clear_value(self.tb_tb_phone)
        return self

    def input_text_tb_tb_account_search(self, text):
        # This is the function to perform setText on web element tb_tb_account_search
        # Using first locator chaining
        self.do.input_text(self.tb_tb_account_search, text)
        return self

    def get_value_tb_tb_account_search(self):
        # This is the function to perform getValue on web element tb_tb_account_search
        # Using first locator chaining
        return self.do.get_value(self.tb_tb_account_search)

    def clear_value_tb_tb_account_search(self):
        # This is the function to perform clearText on web element tb_tb_account_search
        # Using first locator chaining
        self.do.clear_value(self.tb_tb_account_search)
        return self

    def click_opt_opt_account_value_dynamic(self, account_name):
        # This is the function to perform click on web element opt_opt_account_value_dynamic
        self.do.click_first(self.opt_opt_account_value_dynamic.format(account_name))
        return self

    def click_btn_btn_save(self):
        # This is the function to perform click on web element btn_btn_save
        self.do.click_first(self.btn_btn_save)
        return self


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

