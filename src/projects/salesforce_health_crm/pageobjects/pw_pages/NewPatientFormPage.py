from collab.ui.base.base_page_playwright import BasePagePlaywright


class NewPatientFormPage(BasePagePlaywright):
    tb_first_name_field = "role|textbox[name='First Name']"
    tb_last_name_field = "role|textbox[name='Last Name']"
    tb_email_field = "role|textbox[name='Email']"
    tb_account_name_field = "role|textbox[name='Account Name']"
    tb_phone_field = "role|textbox[name='Phone']"
    tb_street_field = "role|textbox[name='Mailing Street']"
    tb_city_field = "role|textbox[name='Mailing City']"
    btn_save_button = "role|button[name='Save']"
    btn_cancel_button = "role|button[name='Cancel']"

    def __init__(self, page):
        super(NewPatientFormPage, self).__init__(page)

    def input_text_tb_first_name_field(self, text):
        # This is the function to perform setText on web element tb_first_name_field
        self.do.input_text(self.tb_first_name_field, text)
        return self

    def get_value_tb_first_name_field(self):
        # This is the function to perform getValue on web element tb_first_name_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_first_name_field, timeout=30000)
        return self.do.get_value(self.tb_first_name_field)

    def clear_value_tb_first_name_field(self):
        # This is the function to perform clearText on web element tb_first_name_field
        self.do.clear_value(self.tb_first_name_field)
        return self

    def get_attribute_tb_first_name_field(self, attribute):
        # This is the function to perform getAttribute on web element tb_first_name_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_first_name_field, timeout=30000)
        return self.do.get_attribute(self.tb_first_name_field, attribute)

    def input_text_tb_last_name_field(self, text):
        # This is the function to perform setText on web element tb_last_name_field
        self.do.input_text(self.tb_last_name_field, text)
        return self

    def get_value_tb_last_name_field(self):
        # This is the function to perform getValue on web element tb_last_name_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_last_name_field, timeout=30000)
        return self.do.get_value(self.tb_last_name_field)

    def clear_value_tb_last_name_field(self):
        # This is the function to perform clearText on web element tb_last_name_field
        self.do.clear_value(self.tb_last_name_field)
        return self

    def get_attribute_tb_last_name_field(self, attribute):
        # This is the function to perform getAttribute on web element tb_last_name_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_last_name_field, timeout=30000)
        return self.do.get_attribute(self.tb_last_name_field, attribute)

    def input_text_tb_email_field(self, text):
        # This is the function to perform setText on web element tb_email_field
        self.do.input_text(self.tb_email_field, text)
        return self

    def get_value_tb_email_field(self):
        # This is the function to perform getValue on web element tb_email_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_email_field, timeout=30000)
        return self.do.get_value(self.tb_email_field)

    def clear_value_tb_email_field(self):
        # This is the function to perform clearText on web element tb_email_field
        self.do.clear_value(self.tb_email_field)
        return self

    def get_attribute_tb_email_field(self, attribute):
        # This is the function to perform getAttribute on web element tb_email_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_email_field, timeout=30000)
        return self.do.get_attribute(self.tb_email_field, attribute)

    def input_text_tb_account_name_field(self, text):
        # This is the function to perform setText on web element tb_account_name_field
        self.do.input_text(self.tb_account_name_field, text)
        return self

    def get_value_tb_account_name_field(self):
        # This is the function to perform getValue on web element tb_account_name_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_account_name_field, timeout=30000)
        return self.do.get_value(self.tb_account_name_field)

    def clear_value_tb_account_name_field(self):
        # This is the function to perform clearText on web element tb_account_name_field
        self.do.clear_value(self.tb_account_name_field)
        return self

    def get_attribute_tb_account_name_field(self, attribute):
        # This is the function to perform getAttribute on web element tb_account_name_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_account_name_field, timeout=30000)
        return self.do.get_attribute(self.tb_account_name_field, attribute)

    def input_text_tb_phone_field(self, text):
        # This is the function to perform setText on web element tb_phone_field
        self.do.input_text(self.tb_phone_field, text)
        return self

    def get_value_tb_phone_field(self):
        # This is the function to perform getValue on web element tb_phone_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_phone_field, timeout=30000)
        return self.do.get_value(self.tb_phone_field)

    def clear_value_tb_phone_field(self):
        # This is the function to perform clearText on web element tb_phone_field
        self.do.clear_value(self.tb_phone_field)
        return self

    def get_attribute_tb_phone_field(self, attribute):
        # This is the function to perform getAttribute on web element tb_phone_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_phone_field, timeout=30000)
        return self.do.get_attribute(self.tb_phone_field, attribute)

    def input_text_tb_street_field(self, text):
        # This is the function to perform setText on web element tb_street_field
        self.do.input_text(self.tb_street_field, text)
        return self

    def get_value_tb_street_field(self):
        # This is the function to perform getValue on web element tb_street_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_street_field, timeout=30000)
        return self.do.get_value(self.tb_street_field)

    def clear_value_tb_street_field(self):
        # This is the function to perform clearText on web element tb_street_field
        self.do.clear_value(self.tb_street_field)
        return self

    def get_attribute_tb_street_field(self, attribute):
        # This is the function to perform getAttribute on web element tb_street_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_street_field, timeout=30000)
        return self.do.get_attribute(self.tb_street_field, attribute)

    def input_text_tb_city_field(self, text):
        # This is the function to perform setText on web element tb_city_field
        self.do.input_text(self.tb_city_field, text)
        return self

    def get_value_tb_city_field(self):
        # This is the function to perform getValue on web element tb_city_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_city_field, timeout=30000)
        return self.do.get_value(self.tb_city_field)

    def clear_value_tb_city_field(self):
        # This is the function to perform clearText on web element tb_city_field
        self.do.clear_value(self.tb_city_field)
        return self

    def get_attribute_tb_city_field(self, attribute):
        # This is the function to perform getAttribute on web element tb_city_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_city_field, timeout=30000)
        return self.do.get_attribute(self.tb_city_field, attribute)

    def click_btn_save_button(self):
        # This is the function to perform click on web element btn_save_button
        self.do.click(self.btn_save_button)
        return self

    def get_text_btn_save_button(self):
        # This is the function to perform getText on web element btn_save_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_save_button, timeout=30000)
        return self.do.get_text(self.btn_save_button)

    def get_attribute_btn_save_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_save_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_save_button, timeout=30000)
        return self.do.get_attribute(self.btn_save_button, attribute)

    def click_btn_cancel_button(self):
        # This is the function to perform click on web element btn_cancel_button
        self.do.click(self.btn_cancel_button)
        return self

    def get_text_btn_cancel_button(self):
        # This is the function to perform getText on web element btn_cancel_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_cancel_button, timeout=30000)
        return self.do.get_text(self.btn_cancel_button)

    def get_attribute_btn_cancel_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_cancel_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_cancel_button, timeout=30000)
        return self.do.get_attribute(self.btn_cancel_button, attribute)

    def is_present_tb_first_name_field(self):
        # This is the function to perform verifyIsElementPresent on web element tb_first_name_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_first_name_field, timeout=30000)
        return self.verify.is_present(self.tb_first_name_field)

    def is_value_tb_first_name_field(self, value):
        # This is the function to perform verifyElementValue on web element tb_first_name_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_first_name_field, timeout=30000)
        return self.verify.is_value(self.tb_first_name_field, value)

    def is_present_tb_last_name_field(self):
        # This is the function to perform verifyIsElementPresent on web element tb_last_name_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_last_name_field, timeout=30000)
        return self.verify.is_present(self.tb_last_name_field)

    def is_value_tb_last_name_field(self, value):
        # This is the function to perform verifyElementValue on web element tb_last_name_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_last_name_field, timeout=30000)
        return self.verify.is_value(self.tb_last_name_field, value)

    def is_present_tb_email_field(self):
        # This is the function to perform verifyIsElementPresent on web element tb_email_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_email_field, timeout=30000)
        return self.verify.is_present(self.tb_email_field)

    def is_value_tb_email_field(self, value):
        # This is the function to perform verifyElementValue on web element tb_email_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_email_field, timeout=30000)
        return self.verify.is_value(self.tb_email_field, value)

    def is_present_tb_account_name_field(self):
        # This is the function to perform verifyIsElementPresent on web element tb_account_name_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_account_name_field, timeout=30000)
        return self.verify.is_present(self.tb_account_name_field)

    def is_value_tb_account_name_field(self, value):
        # This is the function to perform verifyElementValue on web element tb_account_name_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_account_name_field, timeout=30000)
        return self.verify.is_value(self.tb_account_name_field, value)

    def is_present_tb_phone_field(self):
        # This is the function to perform verifyIsElementPresent on web element tb_phone_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_phone_field, timeout=30000)
        return self.verify.is_present(self.tb_phone_field)

    def is_value_tb_phone_field(self, value):
        # This is the function to perform verifyElementValue on web element tb_phone_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_phone_field, timeout=30000)
        return self.verify.is_value(self.tb_phone_field, value)

    def is_present_tb_street_field(self):
        # This is the function to perform verifyIsElementPresent on web element tb_street_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_street_field, timeout=30000)
        return self.verify.is_present(self.tb_street_field)

    def is_present_tb_city_field(self):
        # This is the function to perform verifyIsElementPresent on web element tb_city_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_city_field, timeout=30000)
        return self.verify.is_present(self.tb_city_field)

    def is_present_btn_save_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_save_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_save_button, timeout=30000)
        return self.verify.is_present(self.btn_save_button)

    def is_text_btn_save_button(self, text):
        # This is the function to perform verifyElementText on web element btn_save_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_save_button, timeout=30000)
        return self.verify.is_text(self.btn_save_button, text)

    def is_present_btn_cancel_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_cancel_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_cancel_button, timeout=30000)
        return self.verify.is_present(self.btn_cancel_button)

    def is_text_btn_cancel_button(self, text):
        # This is the function to perform verifyElementText on web element btn_cancel_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_cancel_button, timeout=30000)
        return self.verify.is_text(self.btn_cancel_button, text)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

