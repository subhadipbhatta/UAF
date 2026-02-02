from collab.ui.base.base_page_playwright import BasePagePlaywright


class MfaVerificationPage(BasePagePlaywright):
    lb_verification_heading = "role|heading[name='Verify Your Identity']"
    tb_verification_code_field = "role|textbox[name='Verification Code']"
    btn_verify_button = "role|button[name='Verify']"
    chk_dont_ask_again_checkbox = "role|checkbox[name='Don\'t ask again']"
    link_resend_code_link = "role|link[name='Resend Code']"

    def __init__(self, page):
        super(MfaVerificationPage, self).__init__(page)

    def get_text_lb_verification_heading(self):
        # This is the function to perform getText on web element lb_verification_heading
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_verification_heading, timeout=30000)
        return self.do.get_text(self.lb_verification_heading)

    def input_text_tb_verification_code_field(self, text):
        # This is the function to perform setText on web element tb_verification_code_field
        self.do.input_text(self.tb_verification_code_field, text)
        return self

    def get_value_tb_verification_code_field(self):
        # This is the function to perform getValue on web element tb_verification_code_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_verification_code_field, timeout=30000)
        return self.do.get_value(self.tb_verification_code_field)

    def clear_value_tb_verification_code_field(self):
        # This is the function to perform clearText on web element tb_verification_code_field
        self.do.clear_value(self.tb_verification_code_field)
        return self

    def click_btn_verify_button(self):
        # This is the function to perform click on web element btn_verify_button
        self.do.click(self.btn_verify_button)
        return self

    def get_text_btn_verify_button(self):
        # This is the function to perform getText on web element btn_verify_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_verify_button, timeout=30000)
        return self.do.get_text(self.btn_verify_button)

    def select_option_chk_dont_ask_again_checkbox(self):
        # This is the function to perform check on web element chk_dont_ask_again_checkbox
        # Wait for element to be visible
        self.do.wait_for_visible(self.chk_dont_ask_again_checkbox, timeout=30000)
        self.do.select_option(self.chk_dont_ask_again_checkbox)
        return self

    def deselect_option_chk_dont_ask_again_checkbox(self):
        # This is the function to perform unCheck on web element chk_dont_ask_again_checkbox
        # Wait for element to be visible
        self.do.wait_for_visible(self.chk_dont_ask_again_checkbox, timeout=30000)
        self.do.deselect_option(self.chk_dont_ask_again_checkbox)
        return self

    def is_option_selected_chk_dont_ask_again_checkbox(self):
        # This is the function to perform isChecked on web element chk_dont_ask_again_checkbox
        # Wait for element to be visible
        self.do.wait_for_visible(self.chk_dont_ask_again_checkbox, timeout=30000)
        return self.do.is_option_selected(self.chk_dont_ask_again_checkbox)

    def click_link_resend_code_link(self):
        # This is the function to perform click on web element link_resend_code_link
        self.do.click(self.link_resend_code_link)
        return self

    def get_text_link_resend_code_link(self):
        # This is the function to perform getText on web element link_resend_code_link
        # Wait for element to be visible
        self.do.wait_for_visible(self.link_resend_code_link, timeout=30000)
        return self.do.get_text(self.link_resend_code_link)

    def is_present_lb_verification_heading(self):
        # This is the function to perform verifyIsElementPresent on web element lb_verification_heading
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_verification_heading, timeout=30000)
        return self.verify.is_present(self.lb_verification_heading)

    def is_text_lb_verification_heading(self, text):
        # This is the function to perform verifyElementText on web element lb_verification_heading
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_verification_heading, timeout=30000)
        return self.verify.is_text(self.lb_verification_heading, text)

    def is_present_tb_verification_code_field(self):
        # This is the function to perform verifyIsElementPresent on web element tb_verification_code_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_verification_code_field, timeout=30000)
        return self.verify.is_present(self.tb_verification_code_field)

    def is_value_tb_verification_code_field(self, value):
        # This is the function to perform verifyElementValue on web element tb_verification_code_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_verification_code_field, timeout=30000)
        return self.verify.is_value(self.tb_verification_code_field, value)

    def is_present_btn_verify_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_verify_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_verify_button, timeout=30000)
        return self.verify.is_present(self.btn_verify_button)

    def is_text_btn_verify_button(self, text):
        # This is the function to perform verifyElementText on web element btn_verify_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_verify_button, timeout=30000)
        return self.verify.is_text(self.btn_verify_button, text)

    def is_present_chk_dont_ask_again_checkbox(self):
        # This is the function to perform verifyIsElementPresent on web element chk_dont_ask_again_checkbox
        # Wait for element to be visible
        self.do.wait_for_visible(self.chk_dont_ask_again_checkbox, timeout=30000)
        return self.verify.is_present(self.chk_dont_ask_again_checkbox)

    def is_checked_chk_dont_ask_again_checkbox(self):
        # This is the function to perform verifyIsChecked on web element chk_dont_ask_again_checkbox
        # Wait for element to be visible
        self.do.wait_for_visible(self.chk_dont_ask_again_checkbox, timeout=30000)
        return self.verify.is_checked(self.chk_dont_ask_again_checkbox)

    def is_present_link_resend_code_link(self):
        # This is the function to perform verifyIsElementPresent on web element link_resend_code_link
        # Wait for element to be visible
        self.do.wait_for_visible(self.link_resend_code_link, timeout=30000)
        return self.verify.is_present(self.link_resend_code_link)

    def is_text_link_resend_code_link(self, text):
        # This is the function to perform verifyElementText on web element link_resend_code_link
        # Wait for element to be visible
        self.do.wait_for_visible(self.link_resend_code_link, timeout=30000)
        return self.verify.is_text(self.link_resend_code_link, text)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

