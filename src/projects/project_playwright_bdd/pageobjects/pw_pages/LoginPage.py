from collab.ui.base.base_page_playwright import BasePagePlaywright


class LoginPage(BasePagePlaywright):
    tb_username_field = "id|username"
    tb_password_field = "id|password"
    btn_login_button = "css_selector|button.radius"
    div_flash_message = "id|flash"
    lb_page_title = "css_selector|h2"
    link_logout_button = "css_selector|a.button[href='/logout']"
    lb_secure_area_header = "css_selector|h4.subheader"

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

    def get_text_div_flash_message(self):
        # This is the function to perform getText on web element div_flash_message
        return self.do.get_text(self.div_flash_message)

    def get_attribute_div_flash_message(self, attribute):
        # This is the function to perform getAttribute on web element div_flash_message
        return self.do.get_attribute(self.div_flash_message, attribute)

    def get_text_lb_page_title(self):
        # This is the function to perform getText on web element lb_page_title
        return self.do.get_text(self.lb_page_title)

    def click_link_logout_button(self):
        # This is the function to perform click on web element link_logout_button
        self.do.click(self.link_logout_button)
        return self

    def get_text_link_logout_button(self):
        # This is the function to perform getText on web element link_logout_button
        return self.do.get_text(self.link_logout_button)

    def get_text_lb_secure_area_header(self):
        # This is the function to perform getText on web element lb_secure_area_header
        return self.do.get_text(self.lb_secure_area_header)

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


