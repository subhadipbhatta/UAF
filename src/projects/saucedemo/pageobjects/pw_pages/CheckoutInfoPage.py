from collab.ui.base.base_page_playwright import BasePagePlaywright


class CheckoutInfoPage(BasePagePlaywright):
    tb_first_name_field = "css_selector|[data-test='firstName']"
    tb_last_name_field = "css_selector|[data-test='lastName']"
    tb_postal_code_field = "css_selector|[data-test='postalCode']"
    btn_continue_button = "css_selector|[data-test='continue']"
    btn_cancel_button = "css_selector|[data-test='cancel']"
    lb_page_title = "css_selector|span.title"
    div_error_message = "css_selector|[data-test='error']"

    def __init__(self, page):
        super(CheckoutInfoPage, self).__init__(page)

    def input_text_tb_first_name_field(self, text):
        # This is the function to perform setText on web element tb_first_name_field
        self.do.input_text(self.tb_first_name_field, text)
        return self

    def get_value_tb_first_name_field(self):
        # This is the function to perform getValue on web element tb_first_name_field
        return self.do.get_value(self.tb_first_name_field)

    def clear_value_tb_first_name_field(self):
        # This is the function to perform clearText on web element tb_first_name_field
        self.do.clear_value(self.tb_first_name_field)
        return self

    def get_attribute_tb_first_name_field(self, attribute):
        # This is the function to perform getAttribute on web element tb_first_name_field
        return self.do.get_attribute(self.tb_first_name_field, attribute)

    def input_text_tb_last_name_field(self, text):
        # This is the function to perform setText on web element tb_last_name_field
        self.do.input_text(self.tb_last_name_field, text)
        return self

    def get_value_tb_last_name_field(self):
        # This is the function to perform getValue on web element tb_last_name_field
        return self.do.get_value(self.tb_last_name_field)

    def clear_value_tb_last_name_field(self):
        # This is the function to perform clearText on web element tb_last_name_field
        self.do.clear_value(self.tb_last_name_field)
        return self

    def get_attribute_tb_last_name_field(self, attribute):
        # This is the function to perform getAttribute on web element tb_last_name_field
        return self.do.get_attribute(self.tb_last_name_field, attribute)

    def input_text_tb_postal_code_field(self, text):
        # This is the function to perform setText on web element tb_postal_code_field
        self.do.input_text(self.tb_postal_code_field, text)
        return self

    def get_value_tb_postal_code_field(self):
        # This is the function to perform getValue on web element tb_postal_code_field
        return self.do.get_value(self.tb_postal_code_field)

    def clear_value_tb_postal_code_field(self):
        # This is the function to perform clearText on web element tb_postal_code_field
        self.do.clear_value(self.tb_postal_code_field)
        return self

    def get_attribute_tb_postal_code_field(self, attribute):
        # This is the function to perform getAttribute on web element tb_postal_code_field
        return self.do.get_attribute(self.tb_postal_code_field, attribute)

    def click_btn_continue_button(self):
        # This is the function to perform click on web element btn_continue_button
        self.do.click(self.btn_continue_button)
        return self

    def get_text_btn_continue_button(self):
        # This is the function to perform getText on web element btn_continue_button
        return self.do.get_text(self.btn_continue_button)

    def get_attribute_btn_continue_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_continue_button
        return self.do.get_attribute(self.btn_continue_button, attribute)

    def click_btn_cancel_button(self):
        # This is the function to perform click on web element btn_cancel_button
        self.do.click(self.btn_cancel_button)
        return self

    def get_text_btn_cancel_button(self):
        # This is the function to perform getText on web element btn_cancel_button
        return self.do.get_text(self.btn_cancel_button)

    def get_attribute_btn_cancel_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_cancel_button
        return self.do.get_attribute(self.btn_cancel_button, attribute)

    def get_text_lb_page_title(self):
        # This is the function to perform getText on web element lb_page_title
        return self.do.get_text(self.lb_page_title)

    def get_text_div_error_message(self):
        # This is the function to perform getText on web element div_error_message
        return self.do.get_text(self.div_error_message)

    def get_attribute_div_error_message(self, attribute):
        # This is the function to perform getAttribute on web element div_error_message
        return self.do.get_attribute(self.div_error_message, attribute)

    def is_present_tb_first_name_field(self):
        # This is the function to perform verifyIsElementPresent on web element tb_first_name_field
        return self.verify.is_present(self.tb_first_name_field)

    def is_value_tb_first_name_field(self, value):
        # This is the function to perform verifyElementValue on web element tb_first_name_field
        return self.verify.is_value(self.tb_first_name_field, value)

    def is_present_tb_last_name_field(self):
        # This is the function to perform verifyIsElementPresent on web element tb_last_name_field
        return self.verify.is_present(self.tb_last_name_field)

    def is_value_tb_last_name_field(self, value):
        # This is the function to perform verifyElementValue on web element tb_last_name_field
        return self.verify.is_value(self.tb_last_name_field, value)

    def is_present_tb_postal_code_field(self):
        # This is the function to perform verifyIsElementPresent on web element tb_postal_code_field
        return self.verify.is_present(self.tb_postal_code_field)

    def is_value_tb_postal_code_field(self, value):
        # This is the function to perform verifyElementValue on web element tb_postal_code_field
        return self.verify.is_value(self.tb_postal_code_field, value)

    def is_present_btn_continue_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_continue_button
        return self.verify.is_present(self.btn_continue_button)

    def is_text_btn_continue_button(self, text):
        # This is the function to perform verifyElementText on web element btn_continue_button
        return self.verify.is_text(self.btn_continue_button, text)

    def is_present_btn_cancel_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_cancel_button
        return self.verify.is_present(self.btn_cancel_button)

    def is_text_btn_cancel_button(self, text):
        # This is the function to perform verifyElementText on web element btn_cancel_button
        return self.verify.is_text(self.btn_cancel_button, text)

    def is_present_lb_page_title(self):
        # This is the function to perform verifyIsElementPresent on web element lb_page_title
        return self.verify.is_present(self.lb_page_title)

    def is_text_lb_page_title(self, text):
        # This is the function to perform verifyElementText on web element lb_page_title
        return self.verify.is_text(self.lb_page_title, text)

    def is_present_div_error_message(self):
        # This is the function to perform verifyIsElementPresent on web element div_error_message
        return self.verify.is_present(self.div_error_message)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

