from collab.ui.base.base_page_playwright import BasePagePlaywright


class LoginPage(BasePagePlaywright):
    tb_tb_username = "xpath|//input[@data-test='username']"
    tb_tb_password = "xpath|//input[@data-test='password']"
    btn_btn_login = "xpath|//input[@data-test='login-button']"
    lb_lb_error_message = "xpath|//*[@data-test='error']"

    def __init__(self, page):
        super(LoginPage, self).__init__(page)

    def input_text_tb_tb_username(self, text):
        # This is the function to perform setText on web element tb_tb_username
        # Using first locator chaining
        self.do.input_text(self.tb_tb_username, text)
        return self

    def get_value_tb_tb_username(self):
        # This is the function to perform getValue on web element tb_tb_username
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

    def get_text_lb_lb_error_message(self):
        # This is the function to perform getText on web element lb_lb_error_message
        return self.do.get_text_first(self.lb_lb_error_message)

    def is_present_tb_tb_username(self):
        # This is the function to perform verifyIsElementPresent on web element tb_tb_username
        # Using first locator chaining
        return self.verify.is_present(self.tb_tb_username)

    def is_present_tb_tb_password(self):
        # This is the function to perform verifyIsElementPresent on web element tb_tb_password
        # Using first locator chaining
        return self.verify.is_present(self.tb_tb_password)

    def is_present_btn_btn_login(self):
        # This is the function to perform verifyIsElementPresent on web element btn_btn_login
        # Using first locator chaining
        return self.verify.is_present(self.btn_btn_login)

    def is_present_lb_lb_error_message(self):
        # This is the function to perform verifyIsElementPresent on web element lb_lb_error_message
        # Using first locator chaining
        return self.verify.is_present(self.lb_lb_error_message)

    def is_text_lb_lb_error_message(self, text):
        # This is the function to perform verifyElementText on web element lb_lb_error_message
        # Using first locator chaining
        return self.verify.is_text(self.lb_lb_error_message, text)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

