from collab.ui.base.base_page_playwright import BasePagePlaywright


class RecordTypeSelectionPage(BasePagePlaywright):
    rbtn_record_type_option_dynamic = "css_selector|label:has-text('{}')"
    rbtn_household_radio = "css_selector|label:has-text('Household')"
    rbtn_business_radio = "css_selector|label:has-text('Business')"
    rbtn_person_account_radio = "css_selector|label:has-text('Person Account')"
    btn_next_button = "role|button[name='Next']"
    btn_cancel_button = "role|button[name='Cancel']"

    def __init__(self, page):
        super(RecordTypeSelectionPage, self).__init__(page)

    def click_rbtn_record_type_option_dynamic(self, record_type):
        # This is the function to perform selectRadioButton on web element rbtn_record_type_option_dynamic
        self.do.click_first(self.rbtn_record_type_option_dynamic.format(record_type))
        return self

    def is_option_selected_rbtn_record_type_option_dynamic(self, record_type):
        # This is the function to perform isRadioButtonSelected on web element rbtn_record_type_option_dynamic
        # Wait for element to be visible
        self.do.wait_for_visible(self.rbtn_record_type_option_dynamic.format(record_type), timeout=30000)
        # Using first locator chaining
        return self.do.is_option_selected(self.rbtn_record_type_option_dynamic.format(record_type=record_type))

    def click_rbtn_household_radio(self):
        # This is the function to perform selectRadioButton on web element rbtn_household_radio
        self.do.click_first(self.rbtn_household_radio)
        return self

    def is_option_selected_rbtn_household_radio(self):
        # This is the function to perform isRadioButtonSelected on web element rbtn_household_radio
        # Wait for element to be visible
        self.do.wait_for_visible(self.rbtn_household_radio, timeout=30000)
        # Using first locator chaining
        return self.do.is_option_selected(self.rbtn_household_radio)

    def click_rbtn_business_radio(self):
        # This is the function to perform selectRadioButton on web element rbtn_business_radio
        self.do.click_first(self.rbtn_business_radio)
        return self

    def is_option_selected_rbtn_business_radio(self):
        # This is the function to perform isRadioButtonSelected on web element rbtn_business_radio
        # Wait for element to be visible
        self.do.wait_for_visible(self.rbtn_business_radio, timeout=30000)
        # Using first locator chaining
        return self.do.is_option_selected(self.rbtn_business_radio)

    def click_rbtn_person_account_radio(self):
        # This is the function to perform selectRadioButton on web element rbtn_person_account_radio
        self.do.click_first(self.rbtn_person_account_radio)
        return self

    def is_option_selected_rbtn_person_account_radio(self):
        # This is the function to perform isRadioButtonSelected on web element rbtn_person_account_radio
        # Wait for element to be visible
        self.do.wait_for_visible(self.rbtn_person_account_radio, timeout=30000)
        # Using first locator chaining
        return self.do.is_option_selected(self.rbtn_person_account_radio)

    def click_btn_next_button(self):
        # This is the function to perform click on web element btn_next_button
        self.do.click(self.btn_next_button)
        return self

    def get_text_btn_next_button(self):
        # This is the function to perform getText on web element btn_next_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_next_button, timeout=30000)
        return self.do.get_text(self.btn_next_button)

    def get_attribute_btn_next_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_next_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_next_button, timeout=30000)
        return self.do.get_attribute(self.btn_next_button, attribute)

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

    def is_present_rbtn_record_type_option_dynamic(self, record_type):
        # This is the function to perform verifyIsElementPresent on web element rbtn_record_type_option_dynamic
        # Wait for element to be visible
        self.do.wait_for_visible(self.rbtn_record_type_option_dynamic.format(record_type), timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.rbtn_record_type_option_dynamic.format(record_type))

    def is_present_rbtn_household_radio(self):
        # This is the function to perform verifyIsElementPresent on web element rbtn_household_radio
        # Wait for element to be visible
        self.do.wait_for_visible(self.rbtn_household_radio, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.rbtn_household_radio)

    def is_present_rbtn_business_radio(self):
        # This is the function to perform verifyIsElementPresent on web element rbtn_business_radio
        # Wait for element to be visible
        self.do.wait_for_visible(self.rbtn_business_radio, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.rbtn_business_radio)

    def is_present_rbtn_person_account_radio(self):
        # This is the function to perform verifyIsElementPresent on web element rbtn_person_account_radio
        # Wait for element to be visible
        self.do.wait_for_visible(self.rbtn_person_account_radio, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.rbtn_person_account_radio)

    def is_present_btn_next_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_next_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_next_button, timeout=30000)
        return self.verify.is_present(self.btn_next_button)

    def is_text_btn_next_button(self, text):
        # This is the function to perform verifyElementText on web element btn_next_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_next_button, timeout=30000)
        return self.verify.is_text(self.btn_next_button, text)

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

