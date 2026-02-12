from collab.ui.base.base_page_playwright import BasePagePlaywright


class CheckoutStep1Page(BasePagePlaywright):
    tb_tb_first_name = "xpath|//input[@data-test='firstName']"
    tb_tb_last_name = "xpath|//input[@data-test='lastName']"
    tb_tb_postal_code = "xpath|//input[@data-test='postalCode']"
    btn_btn_continue = "xpath|//input[@data-test='continue']"
    lb_lb_error_message = "xpath|//*[@data-test='error']"

    def __init__(self, page):
        super(CheckoutStep1Page, self).__init__(page)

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

    def input_text_tb_tb_postal_code(self, text):
        # This is the function to perform setText on web element tb_tb_postal_code
        # Using first locator chaining
        self.do.input_text(self.tb_tb_postal_code, text)
        return self

    def get_value_tb_tb_postal_code(self):
        # This is the function to perform getValue on web element tb_tb_postal_code
        # Using first locator chaining
        return self.do.get_value(self.tb_tb_postal_code)

    def clear_value_tb_tb_postal_code(self):
        # This is the function to perform clearText on web element tb_tb_postal_code
        # Using first locator chaining
        self.do.clear_value(self.tb_tb_postal_code)
        return self

    def click_btn_btn_continue(self):
        # This is the function to perform click on web element btn_btn_continue
        self.do.click_first(self.btn_btn_continue)
        return self

    def get_text_lb_lb_error_message(self):
        # This is the function to perform getText on web element lb_lb_error_message
        return self.do.get_text_first(self.lb_lb_error_message)

    def is_present_tb_tb_first_name(self):
        # This is the function to perform verifyIsElementPresent on web element tb_tb_first_name
        # Using first locator chaining
        return self.verify.is_present(self.tb_tb_first_name)

    def is_present_tb_tb_last_name(self):
        # This is the function to perform verifyIsElementPresent on web element tb_tb_last_name
        # Using first locator chaining
        return self.verify.is_present(self.tb_tb_last_name)

    def is_present_tb_tb_postal_code(self):
        # This is the function to perform verifyIsElementPresent on web element tb_tb_postal_code
        # Using first locator chaining
        return self.verify.is_present(self.tb_tb_postal_code)

    def is_present_btn_btn_continue(self):
        # This is the function to perform verifyIsElementPresent on web element btn_btn_continue
        # Using first locator chaining
        return self.verify.is_present(self.btn_btn_continue)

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

