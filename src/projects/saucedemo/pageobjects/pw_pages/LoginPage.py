from collab.ui.base.base_page_playwright import BasePagePlaywright


class LoginPage(BasePagePlaywright):
    tb_username_field = "css_selector|[data-test='username']"
    tb_password_field = "css_selector|[data-test='password']"
    btn_login_button = "css_selector|[data-test='login-button']"
    div_error_message = "css_selector|[data-test='error']"
    div_login_logo = "css_selector|.login_logo"

    def __init__(self, page):
        super(LoginPage, self).__init__(page)

    def input_text_tb_username_field(self, text):
        # This is the function to perform setText on web element tb_username_field
        self.do.input_text(self.tb_username_field, text)
        return self

    def get_value_tb_username_field(self):
        # This is the function to perform getValue on web element tb_username_field
        return self.do.get_value(self.tb_username_field)

    def clear_value_tb_username_field(self):
        # This is the function to perform clearText on web element tb_username_field
        self.do.clear_value(self.tb_username_field)
        return self

    def get_attribute_tb_username_field(self, attribute):
        # This is the function to perform getAttribute on web element tb_username_field
        return self.do.get_attribute(self.tb_username_field, attribute)

    def input_text_tb_password_field(self, text):
        # This is the function to perform setText on web element tb_password_field
        self.do.input_text(self.tb_password_field, text)
        return self

    def get_value_tb_password_field(self):
        # This is the function to perform getValue on web element tb_password_field
        return self.do.get_value(self.tb_password_field)

    def clear_value_tb_password_field(self):
        # This is the function to perform clearText on web element tb_password_field
        self.do.clear_value(self.tb_password_field)
        return self

    def get_attribute_tb_password_field(self, attribute):
        # This is the function to perform getAttribute on web element tb_password_field
        return self.do.get_attribute(self.tb_password_field, attribute)

    def click_btn_login_button(self):
        # This is the function to perform click on web element btn_login_button
        self.do.click(self.btn_login_button)
        return self

    def get_text_btn_login_button(self):
        # This is the function to perform getText on web element btn_login_button
        return self.do.get_text(self.btn_login_button)

    def get_attribute_btn_login_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_login_button
        return self.do.get_attribute(self.btn_login_button, attribute)

    def get_text_div_error_message(self):
        # This is the function to perform getText on web element div_error_message
        return self.do.get_text(self.div_error_message)

    def get_attribute_div_error_message(self, attribute):
        # This is the function to perform getAttribute on web element div_error_message
        return self.do.get_attribute(self.div_error_message, attribute)

    def get_text_div_login_logo(self):
        # This is the function to perform getText on web element div_login_logo
        return self.do.get_text(self.div_login_logo)

    def is_present_tb_username_field(self):
        # This is the function to perform verifyIsElementPresent on web element tb_username_field
        return self.verify.is_present(self.tb_username_field)

    def is_value_tb_username_field(self, value):
        # This is the function to perform verifyElementValue on web element tb_username_field
        return self.verify.is_value(self.tb_username_field, value)

    def is_present_tb_password_field(self):
        # This is the function to perform verifyIsElementPresent on web element tb_password_field
        return self.verify.is_present(self.tb_password_field)

    def is_value_tb_password_field(self, value):
        # This is the function to perform verifyElementValue on web element tb_password_field
        return self.verify.is_value(self.tb_password_field, value)

    def is_present_btn_login_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_login_button
        return self.verify.is_present(self.btn_login_button)

    def is_text_btn_login_button(self, text):
        # This is the function to perform verifyElementText on web element btn_login_button
        return self.verify.is_text(self.btn_login_button, text)

    def is_present_div_error_message(self):
        # This is the function to perform verifyIsElementPresent on web element div_error_message
        return self.verify.is_present(self.div_error_message)

    def is_present_div_login_logo(self):
        # This is the function to perform verifyIsElementPresent on web element div_login_logo
        return self.verify.is_present(self.div_login_logo)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    def login_with_credentials(self, username: str, password: str):
        """Custom composite method for login flow."""
        self.input_text_tb_username_field(username)
        self.input_text_tb_password_field(password)
        self.click_btn_login_button()
        return self
    def login_as_standard_user(self):
        """Login with standard_user credentials."""
        return self.login_with_credentials("standard_user", "secret_sauce")
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

