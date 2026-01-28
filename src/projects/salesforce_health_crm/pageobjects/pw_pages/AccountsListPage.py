from collab.ui.base.base_page_playwright import BasePagePlaywright


class AccountsListPage(BasePagePlaywright):
    btn_new_button = "role|button[name='New']"
    tb_search_list_field = "role|searchbox[name='Search this list...']"
    btn_refresh_button = "role|button[name='Refresh']"
    lb_accounts_heading = "css_selector|span:has-text('Accounts')"
    link_patient_link_dynamic = "role|link[name='{}']"

    def __init__(self, page):
        super(AccountsListPage, self).__init__(page)

    def click_btn_new_button(self):
        # This is the function to perform click on web element btn_new_button
        self.do.click(self.btn_new_button)
        return self

    def get_text_btn_new_button(self):
        # This is the function to perform getText on web element btn_new_button
        return self.do.get_text(self.btn_new_button)

    def get_attribute_btn_new_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_new_button
        return self.do.get_attribute(self.btn_new_button, attribute)

    def input_text_tb_search_list_field(self, text):
        # This is the function to perform setText on web element tb_search_list_field
        self.do.input_text(self.tb_search_list_field, text)
        return self

    def get_value_tb_search_list_field(self):
        # This is the function to perform getValue on web element tb_search_list_field
        return self.do.get_value(self.tb_search_list_field)

    def clear_value_tb_search_list_field(self):
        # This is the function to perform clearText on web element tb_search_list_field
        self.do.clear_value(self.tb_search_list_field)
        return self

    def get_attribute_tb_search_list_field(self, attribute):
        # This is the function to perform getAttribute on web element tb_search_list_field
        return self.do.get_attribute(self.tb_search_list_field, attribute)

    def click_btn_refresh_button(self):
        # This is the function to perform click on web element btn_refresh_button
        self.do.click(self.btn_refresh_button)
        return self

    def get_text_btn_refresh_button(self):
        # This is the function to perform getText on web element btn_refresh_button
        return self.do.get_text(self.btn_refresh_button)

    def get_attribute_btn_refresh_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_refresh_button
        return self.do.get_attribute(self.btn_refresh_button, attribute)

    def get_text_lb_accounts_heading(self):
        # This is the function to perform getText on web element lb_accounts_heading
        return self.do.get_text(self.lb_accounts_heading)

    def click_link_patient_link_dynamic(self, patient_name):
        # This is the function to perform click on web element link_patient_link_dynamic
        # Wait for element to be visible
        self.do.wait_for_visible(self.link_patient_link_dynamic.format(patient_name), timeout=30000)
        self.do.click_first(self.link_patient_link_dynamic.format(patient_name))
        return self

    def get_text_link_patient_link_dynamic(self, patient_name):
        # This is the function to perform getText on web element link_patient_link_dynamic
        # Wait for element to be visible
        self.do.wait_for_visible(self.link_patient_link_dynamic.format(patient_name), timeout=30000)
        return self.do.get_text_first(self.link_patient_link_dynamic.format(patient_name))

    def is_present_btn_new_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_new_button
        return self.verify.is_present(self.btn_new_button)

    def is_text_btn_new_button(self, text):
        # This is the function to perform verifyElementText on web element btn_new_button
        return self.verify.is_text(self.btn_new_button, text)

    def is_present_tb_search_list_field(self):
        # This is the function to perform verifyIsElementPresent on web element tb_search_list_field
        return self.verify.is_present(self.tb_search_list_field)

    def is_value_tb_search_list_field(self, value):
        # This is the function to perform verifyElementValue on web element tb_search_list_field
        return self.verify.is_value(self.tb_search_list_field, value)

    def is_present_btn_refresh_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_refresh_button
        return self.verify.is_present(self.btn_refresh_button)

    def is_text_btn_refresh_button(self, text):
        # This is the function to perform verifyElementText on web element btn_refresh_button
        return self.verify.is_text(self.btn_refresh_button, text)

    def is_text_lb_accounts_heading(self, text):
        # This is the function to perform verifyElementText on web element lb_accounts_heading
        return self.verify.is_text(self.lb_accounts_heading, text)

    def is_present_lb_accounts_heading(self):
        # This is the function to perform verifyIsElementPresent on web element lb_accounts_heading
        return self.verify.is_present(self.lb_accounts_heading)

    def is_present_link_patient_link_dynamic(self, patient_name):
        # This is the function to perform verifyIsElementPresent on web element link_patient_link_dynamic
        # Wait for element to be visible
        self.do.wait_for_visible(self.link_patient_link_dynamic.format(patient_name), timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.link_patient_link_dynamic.format(patient_name))

    def is_text_link_patient_link_dynamic(self, text, patient_name):
        # This is the function to perform verifyElementText on web element link_patient_link_dynamic
        # Wait for element to be visible
        self.do.wait_for_visible(self.link_patient_link_dynamic.format(patient_name), timeout=30000)
        # Using first locator chaining
        return self.verify.is_text(self.link_patient_link_dynamic.format(patient_name), text)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

