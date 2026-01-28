from collab.ui.base.base_page_playwright import BasePagePlaywright


class LoginPage(BasePagePlaywright):
    tb_username_field = "role|textbox[name='Username']"
    tb_password_field = "role|textbox[name='Password']"
    btn_login_button = "role|button[name='Log In']"
    chk_remember_me_checkbox = "role|checkbox[name='Remember me']"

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

    def select_option_chk_remember_me_checkbox(self):
        # This is the function to perform check on web element chk_remember_me_checkbox
        self.do.select_option(self.chk_remember_me_checkbox)
        return self

    def deselect_option_chk_remember_me_checkbox(self):
        # This is the function to perform unCheck on web element chk_remember_me_checkbox
        self.do.deselect_option(self.chk_remember_me_checkbox)
        return self

    def is_option_selected_chk_remember_me_checkbox(self):
        # This is the function to perform isChecked on web element chk_remember_me_checkbox
        return self.do.is_option_selected(self.chk_remember_me_checkbox)

    def get_attribute_chk_remember_me_checkbox(self, attribute):
        # This is the function to perform getAttribute on web element chk_remember_me_checkbox
        return self.do.get_attribute(self.chk_remember_me_checkbox, attribute)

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

    def is_present_chk_remember_me_checkbox(self):
        # This is the function to perform verifyIsElementPresent on web element chk_remember_me_checkbox
        return self.verify.is_present(self.chk_remember_me_checkbox)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

