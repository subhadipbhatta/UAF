from collab.ui.base.base_page_playwright import BasePagePlaywright


class ExamplePageWithWaitAndChain(BasePagePlaywright):
    link_patient_link_dynamic = "role|link[name='{}']"
    lb_accounts_heading = "css_selector|span:has-text("Accounts")"
    btn_more_tabs_button = "role|button[name='More Tabs']"
    div_loading_spinner = "css_selector|[data-test='loading']"

    def __init__(self, page):
        super(ExamplePageWithWaitAndChain, self).__init__(page)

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

    def get_text_lb_accounts_heading(self):
        # This is the function to perform getText on web element lb_accounts_heading
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_accounts_heading, timeout=20000)
        return self.do.get_text(self.lb_accounts_heading)

    def click_btn_more_tabs_button(self):
        # This is the function to perform click on web element btn_more_tabs_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_more_tabs_button, timeout=10000)
        self.do.click_first(self.btn_more_tabs_button)
        return self

    def get_text_btn_more_tabs_button(self):
        # This is the function to perform getText on web element btn_more_tabs_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_more_tabs_button, timeout=10000)
        return self.do.get_text_first(self.btn_more_tabs_button)

    def get_attribute_btn_more_tabs_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_more_tabs_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_more_tabs_button, timeout=10000)
        # Using first locator chaining
        return self.do.get_attribute(self.btn_more_tabs_button, attribute)

    def get_text_div_loading_spinner(self):
        # This is the function to perform getText on web element div_loading_spinner
        # Wait for element to be hidden
        self.do.wait_for_hidden(self.div_loading_spinner, timeout=15000)
        return self.do.get_text(self.div_loading_spinner)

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

    def is_text_lb_accounts_heading(self, text):
        # This is the function to perform verifyElementText on web element lb_accounts_heading
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_accounts_heading, timeout=20000)
        return self.verify.is_text(self.lb_accounts_heading, text)

    def is_present_lb_accounts_heading(self):
        # This is the function to perform verifyIsElementPresent on web element lb_accounts_heading
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_accounts_heading, timeout=20000)
        return self.verify.is_present(self.lb_accounts_heading)

    def is_present_btn_more_tabs_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_more_tabs_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_more_tabs_button, timeout=10000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_more_tabs_button)

    def is_text_btn_more_tabs_button(self, text):
        # This is the function to perform verifyElementText on web element btn_more_tabs_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_more_tabs_button, timeout=10000)
        # Using first locator chaining
        return self.verify.is_text(self.btn_more_tabs_button, text)

    def is_present_div_loading_spinner(self):
        # This is the function to perform verifyIsElementPresent on web element div_loading_spinner
        # Wait for element to be hidden
        self.do.wait_for_hidden(self.div_loading_spinner, timeout=15000)
        return self.verify.is_present(self.div_loading_spinner)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

