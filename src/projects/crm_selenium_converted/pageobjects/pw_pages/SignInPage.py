from collab.ui.base.base_page_playwright import BasePagePlaywright


class SignInPage(BasePagePlaywright):
    tb_tb_email = "xpath|//input[@id='email']"
    tb_tb_password = "xpath|//input[@id='password']"
    btn_btn_sign_in = "xpath|//button[normalize-space()='Sign in']"
    div_div_alert_error = "xpath|//div[@role='alert']"
    link_link_forgot_password = "xpath|//a[normalize-space()='Forgot password?']"
    link_link_sign_up = "xpath|//a[normalize-space()='Sign up']"
    lb_lb_email_error = "xpath|//span[@id='email-error']"
    lb_lb_password_error = "xpath|//span[@id='password-error']"
    link_link_account_dropdown = "xpath|//a[@id='user-dropdown']//span[2]"
    link_link_sign_out = "xpath|//a[normalize-space()='Sign Out']"

    def __init__(self, page):
        super(SignInPage, self).__init__(page)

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

    def click_btn_btn_sign_in(self):
        # This is the function to perform click on web element btn_btn_sign_in
        self.do.click_first(self.btn_btn_sign_in)
        return self

    def get_text_div_div_alert_error(self):
        # This is the function to perform getText on web element div_div_alert_error
        return self.do.get_text_first(self.div_div_alert_error)

    def click_link_link_forgot_password(self):
        # This is the function to perform click on web element link_link_forgot_password
        self.do.click_first(self.link_link_forgot_password)
        return self

    def get_text_link_link_forgot_password(self):
        # This is the function to perform getText on web element link_link_forgot_password
        return self.do.get_text_first(self.link_link_forgot_password)

    def click_link_link_sign_up(self):
        # This is the function to perform click on web element link_link_sign_up
        self.do.click_first(self.link_link_sign_up)
        return self

    def get_text_link_link_sign_up(self):
        # This is the function to perform getText on web element link_link_sign_up
        return self.do.get_text_first(self.link_link_sign_up)

    def get_text_lb_lb_email_error(self):
        # This is the function to perform getText on web element lb_lb_email_error
        return self.do.get_text_first(self.lb_lb_email_error)

    def get_text_lb_lb_password_error(self):
        # This is the function to perform getText on web element lb_lb_password_error
        return self.do.get_text_first(self.lb_lb_password_error)

    def click_link_link_account_dropdown(self):
        # This is the function to perform click on web element link_link_account_dropdown
        self.do.click_first(self.link_link_account_dropdown)
        return self

    def click_link_link_sign_out(self):
        # This is the function to perform click on web element link_link_sign_out
        self.do.click_first(self.link_link_sign_out)
        return self

    def is_present_tb_tb_email(self):
        # This is the function to perform verifyIsElementPresent on web element tb_tb_email
        # Using first locator chaining
        return self.verify.is_present(self.tb_tb_email)

    def is_present_tb_tb_password(self):
        # This is the function to perform verifyIsElementPresent on web element tb_tb_password
        # Using first locator chaining
        return self.verify.is_present(self.tb_tb_password)

    def is_present_btn_btn_sign_in(self):
        # This is the function to perform verifyIsElementPresent on web element btn_btn_sign_in
        # Using first locator chaining
        return self.verify.is_present(self.btn_btn_sign_in)

    def is_present_div_div_alert_error(self):
        # This is the function to perform verifyIsElementPresent on web element div_div_alert_error
        # Using first locator chaining
        return self.verify.is_present(self.div_div_alert_error)

    def is_present_link_link_forgot_password(self):
        # This is the function to perform verifyIsElementPresent on web element link_link_forgot_password
        # Using first locator chaining
        return self.verify.is_present(self.link_link_forgot_password)

    def is_present_link_link_sign_up(self):
        # This is the function to perform verifyIsElementPresent on web element link_link_sign_up
        # Using first locator chaining
        return self.verify.is_present(self.link_link_sign_up)

    def is_text_lb_lb_email_error(self, text):
        # This is the function to perform verifyElementText on web element lb_lb_email_error
        # Using first locator chaining
        return self.verify.is_text(self.lb_lb_email_error, text)

    def is_present_lb_lb_email_error(self):
        # This is the function to perform verifyIsElementPresent on web element lb_lb_email_error
        # Using first locator chaining
        return self.verify.is_present(self.lb_lb_email_error)

    def is_text_lb_lb_password_error(self, text):
        # This is the function to perform verifyElementText on web element lb_lb_password_error
        # Using first locator chaining
        return self.verify.is_text(self.lb_lb_password_error, text)

    def is_present_lb_lb_password_error(self):
        # This is the function to perform verifyIsElementPresent on web element lb_lb_password_error
        # Using first locator chaining
        return self.verify.is_present(self.lb_lb_password_error)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

