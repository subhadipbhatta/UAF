from projects.project_playwright_bdd.pageobjects.pw_actions.LoginPage import LoginPage


class LoginPageVerification(LoginPage):
    def __init__(self, page):
        super(LoginPageVerification, self).__init__(page)

    def is_present_tb_username_field(self):
        # This is the function to perform verifyIsElementPresent on web element tb_username_field
        return self.verify.is_present(self.tb_username_field)

    def is_value_tb_username_field(self, value):
        # This is the function to perform verifyElementValue on web element tb_username_field
        return self.verify.is_value(self.tb_username_field, value)

    def is_present_tb_password_field(self):
        # This is the function to perform verifyIsElementPresent on web element tb_password_field
        return self.verify.is_present(self.tb_password_field)

    def is_present_btn_login_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_login_button
        return self.verify.is_present(self.btn_login_button)

    def is_text_btn_login_button(self, text):
        # This is the function to perform verifyElementText on web element btn_login_button
        return self.verify.is_text(self.btn_login_button, text)

    def is_present_div_flash_message(self):
        # This is the function to perform verifyIsElementPresent on web element div_flash_message
        return self.verify.is_present(self.div_flash_message)

    def is_present_lb_page_title(self):
        # This is the function to perform verifyIsElementPresent on web element lb_page_title
        return self.verify.is_present(self.lb_page_title)

    def is_text_lb_page_title(self, text):
        # This is the function to perform verifyElementText on web element lb_page_title
        return self.verify.is_text(self.lb_page_title, text)

    def is_present_link_logout_button(self):
        # This is the function to perform verifyIsElementPresent on web element link_logout_button
        return self.verify.is_present(self.link_logout_button)

    def is_present_lb_secure_area_header(self):
        # This is the function to perform verifyIsElementPresent on web element lb_secure_area_header
        return self.verify.is_present(self.lb_secure_area_header)

    def is_text_lb_secure_area_header(self, text):
        # This is the function to perform verifyElementText on web element lb_secure_area_header
        return self.verify.is_text(self.lb_secure_area_header, text)


