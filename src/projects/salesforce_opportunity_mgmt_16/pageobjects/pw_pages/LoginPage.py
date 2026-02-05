from collab.ui.base.base_page_playwright import BasePagePlaywright


class LoginPage(BasePagePlaywright):
    tb_tb_username = "css_selector|input#username"
    tb_tb_password = "css_selector|input#password"
    btn_btn_login = "css_selector|input#Login"
    chk_chk_remember_me = "css_selector|input#rememberUn"
    link_link_forgot_password = "css_selector|a#forgot_password_link"

    def __init__(self, page):
        super(LoginPage, self).__init__(page)

    def input_text_tb_tb_username(self, text):
        # This is the function to perform setText on web element tb_tb_username
        # Using first locator chaining
        self.do.input_text(self.tb_tb_username, text)
        return self

    def get_value_tb_tb_username(self):
        # This is the function to perform getValue on web element tb_tb_username
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_tb_username, timeout=30000)
        # Using first locator chaining
        return self.do.get_value(self.tb_tb_username)

    def clear_value_tb_tb_username(self):
        # This is the function to perform clearText on web element tb_tb_username
        # Using first locator chaining
        self.do.clear_value(self.tb_tb_username)
        return self

    def input_text_tb_tb_password(self, text):
        # This is the function to perform setText on web element tb_tb_password
        # Using first locator chaining
        self.do.input_text(self.tb_tb_password, text)
        return self

    def get_value_tb_tb_password(self):
        # This is the function to perform getValue on web element tb_tb_password
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_tb_password, timeout=30000)
        # Using first locator chaining
        return self.do.get_value(self.tb_tb_password)

    def clear_value_tb_tb_password(self):
        # This is the function to perform clearText on web element tb_tb_password
        # Using first locator chaining
        self.do.clear_value(self.tb_tb_password)
        return self

    def click_btn_btn_login(self):
        # This is the function to perform click on web element btn_btn_login
        self.do.click_first(self.btn_btn_login)
        return self

    def select_option_chk_chk_remember_me(self):
        # This is the function to perform check on web element chk_chk_remember_me
        # Wait for element to be visible
        self.do.wait_for_visible(self.chk_chk_remember_me, timeout=30000)
        # Using first locator chaining
        self.do.select_option(self.chk_chk_remember_me)
        return self

    def deselect_option_chk_chk_remember_me(self):
        # This is the function to perform unCheck on web element chk_chk_remember_me
        # Wait for element to be visible
        self.do.wait_for_visible(self.chk_chk_remember_me, timeout=30000)
        # Using first locator chaining
        self.do.deselect_option(self.chk_chk_remember_me)
        return self

    def is_option_selected_chk_chk_remember_me(self):
        # This is the function to perform isChecked on web element chk_chk_remember_me
        # Wait for element to be visible
        self.do.wait_for_visible(self.chk_chk_remember_me, timeout=30000)
        # Using first locator chaining
        return self.do.is_option_selected(self.chk_chk_remember_me)

    def click_link_link_forgot_password(self):
        # This is the function to perform click on web element link_link_forgot_password
        self.do.click_first(self.link_link_forgot_password)
        return self

    def get_text_link_link_forgot_password(self):
        # This is the function to perform getText on web element link_link_forgot_password
        # Wait for element to be visible
        self.do.wait_for_visible(self.link_link_forgot_password, timeout=30000)
        return self.do.get_text_first(self.link_link_forgot_password)

    def is_present_tb_tb_username(self):
        # This is the function to perform verifyIsElementPresent on web element tb_tb_username
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_tb_username, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.tb_tb_username)

    def is_present_tb_tb_password(self):
        # This is the function to perform verifyIsElementPresent on web element tb_tb_password
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_tb_password, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.tb_tb_password)

    def is_present_btn_btn_login(self):
        # This is the function to perform verifyIsElementPresent on web element btn_btn_login
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_btn_login, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_btn_login)

    def is_present_chk_chk_remember_me(self):
        # This is the function to perform verifyIsElementPresent on web element chk_chk_remember_me
        # Wait for element to be visible
        self.do.wait_for_visible(self.chk_chk_remember_me, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.chk_chk_remember_me)

    def is_present_link_link_forgot_password(self):
        # This is the function to perform verifyIsElementPresent on web element link_link_forgot_password
        # Wait for element to be visible
        self.do.wait_for_visible(self.link_link_forgot_password, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.link_link_forgot_password)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

