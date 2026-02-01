from collab.ui.base.base_page_playwright import BasePagePlaywright


class CareActivityFormPage(BasePagePlaywright):
    tb_activity_name_field = "css_selector|label:has-text('Activity Name') ~ input"
    cmb_activity_type_combobox = "role|combobox[name='Activity Type']"
    ta_description_field = "css_selector|label:has-text('Description') ~ textarea"
    cmb_status_combobox = "role|combobox[name='Status']"
    btn_save_button = "css_selector|div.slds-modal button:has-text('Save')"
    btn_cancel_button = "css_selector|div.slds-modal button:has-text('Cancel')"

    def __init__(self, page):
        super(CareActivityFormPage, self).__init__(page)

    def input_text_tb_activity_name_field(self, text):
        # This is the function to perform setText on web element tb_activity_name_field
        # Using first locator chaining
        self.do.input_text(self.tb_activity_name_field, text)
        return self

    def get_value_tb_activity_name_field(self):
        # This is the function to perform getValue on web element tb_activity_name_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_activity_name_field, timeout=30000)
        # Using first locator chaining
        return self.do.get_value(self.tb_activity_name_field)

    def clear_value_tb_activity_name_field(self):
        # This is the function to perform clearText on web element tb_activity_name_field
        # Using first locator chaining
        self.do.clear_value(self.tb_activity_name_field)
        return self

    def click_cmb_activity_type_combobox(self):
        # This is the function to perform click on web element cmb_activity_type_combobox
        self.do.click_first(self.cmb_activity_type_combobox)
        return self

    def select_option_by_click_cmb_activity_type_combobox(self):
        # This is the function to perform selectOption on web element cmb_activity_type_combobox
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_activity_type_combobox, timeout=30000)
        # Using first locator chaining
        self.do.select_option_by_click(self.cmb_activity_type_combobox)
        return self

    def get_selected_option_text_cmb_activity_type_combobox(self):
        # This is the function to perform getSelectedOption on web element cmb_activity_type_combobox
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_activity_type_combobox, timeout=30000)
        # Using first locator chaining
        return self.do.get_selected_option_text(self.cmb_activity_type_combobox)

    def input_text_ta_description_field(self, text):
        # This is the function to perform setText on web element ta_description_field
        # Using first locator chaining
        self.do.input_text(self.ta_description_field, text)
        return self

    def get_value_ta_description_field(self):
        # This is the function to perform getValue on web element ta_description_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.ta_description_field, timeout=30000)
        # Using first locator chaining
        return self.do.get_value(self.ta_description_field)

    def clear_value_ta_description_field(self):
        # This is the function to perform clearText on web element ta_description_field
        # Using first locator chaining
        self.do.clear_value(self.ta_description_field)
        return self

    def click_cmb_status_combobox(self):
        # This is the function to perform click on web element cmb_status_combobox
        self.do.click_first(self.cmb_status_combobox)
        return self

    def select_option_by_click_cmb_status_combobox(self):
        # This is the function to perform selectOption on web element cmb_status_combobox
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_status_combobox, timeout=30000)
        # Using first locator chaining
        self.do.select_option_by_click(self.cmb_status_combobox)
        return self

    def get_selected_option_text_cmb_status_combobox(self):
        # This is the function to perform getSelectedOption on web element cmb_status_combobox
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_status_combobox, timeout=30000)
        # Using first locator chaining
        return self.do.get_selected_option_text(self.cmb_status_combobox)

    def click_btn_save_button(self):
        # This is the function to perform click on web element btn_save_button
        self.do.click_first(self.btn_save_button)
        return self

    def click_btn_cancel_button(self):
        # This is the function to perform click on web element btn_cancel_button
        self.do.click_first(self.btn_cancel_button)
        return self

    def is_present_tb_activity_name_field(self):
        # This is the function to perform verifyIsElementPresent on web element tb_activity_name_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_activity_name_field, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.tb_activity_name_field)

    def is_value_tb_activity_name_field(self, value):
        # This is the function to perform verifyElementValue on web element tb_activity_name_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_activity_name_field, timeout=30000)
        # Using first locator chaining
        return self.verify.is_value(self.tb_activity_name_field, value)

    def is_present_cmb_activity_type_combobox(self):
        # This is the function to perform verifyIsElementPresent on web element cmb_activity_type_combobox
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_activity_type_combobox, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.cmb_activity_type_combobox)

    def is_option_selected_text_cmb_activity_type_combobox(self, text):
        # This is the function to perform verifySelectedOption on web element cmb_activity_type_combobox
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_activity_type_combobox, timeout=30000)
        # Using first locator chaining
        return self.verify.is_option_selected_text(self.cmb_activity_type_combobox, text)

    def is_present_ta_description_field(self):
        # This is the function to perform verifyIsElementPresent on web element ta_description_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.ta_description_field, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.ta_description_field)

    def is_value_ta_description_field(self, value):
        # This is the function to perform verifyElementValue on web element ta_description_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.ta_description_field, timeout=30000)
        # Using first locator chaining
        return self.verify.is_value(self.ta_description_field, value)

    def is_present_cmb_status_combobox(self):
        # This is the function to perform verifyIsElementPresent on web element cmb_status_combobox
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_status_combobox, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.cmb_status_combobox)

    def is_option_selected_text_cmb_status_combobox(self, text):
        # This is the function to perform verifySelectedOption on web element cmb_status_combobox
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_status_combobox, timeout=30000)
        # Using first locator chaining
        return self.verify.is_option_selected_text(self.cmb_status_combobox, text)

    def is_present_btn_save_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_save_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_save_button, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_save_button)

    def is_present_btn_cancel_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_cancel_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_cancel_button, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_cancel_button)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

