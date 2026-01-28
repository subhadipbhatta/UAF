from collab.ui.base.base_page_playwright import BasePagePlaywright


class PatientDetailPage(BasePagePlaywright):
    lb_patient_card_heading = "text|Patient Card"
    lb_patient_name_label = "text|John Doe"
    lb_phone_label = "text|Phone"
    link_email_link = "role|link[name='john.doe@example.com']"
    lb_account_name_label = "text|Account Name"
    btn_more_tabs_button = "role|button[name='More Tabs']"
    btn_care_plan_menu_item = "role|menuitem[name='Care Plan']"
    lb_patient_card_text = "text|Patient Card"
    btn_details_tab = "role|tab[name='Details']"

    def __init__(self, page):
        super(PatientDetailPage, self).__init__(page)

    def get_text_lb_patient_card_heading(self):
        # This is the function to perform getText on web element lb_patient_card_heading
        return self.do.get_text(self.lb_patient_card_heading)

    def get_text_lb_patient_name_label(self):
        # This is the function to perform getText on web element lb_patient_name_label
        return self.do.get_text(self.lb_patient_name_label)

    def get_text_lb_phone_label(self):
        # This is the function to perform getText on web element lb_phone_label
        return self.do.get_text(self.lb_phone_label)

    def click_link_email_link(self):
        # This is the function to perform click on web element link_email_link
        self.do.click(self.link_email_link)
        return self

    def get_text_link_email_link(self):
        # This is the function to perform getText on web element link_email_link
        return self.do.get_text(self.link_email_link)

    def get_text_lb_account_name_label(self):
        # This is the function to perform getText on web element lb_account_name_label
        return self.do.get_text(self.lb_account_name_label)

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

    def click_btn_care_plan_menu_item(self):
        # This is the function to perform click on web element btn_care_plan_menu_item
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_care_plan_menu_item, timeout=20000)
        self.do.click_first(self.btn_care_plan_menu_item)
        return self

    def get_text_btn_care_plan_menu_item(self):
        # This is the function to perform getText on web element btn_care_plan_menu_item
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_care_plan_menu_item, timeout=20000)
        return self.do.get_text_first(self.btn_care_plan_menu_item)

    def get_text_lb_patient_card_text(self):
        # This is the function to perform getText on web element lb_patient_card_text
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_patient_card_text, timeout=30000)
        return self.do.get_text_first(self.lb_patient_card_text)

    def click_btn_details_tab(self):
        # This is the function to perform click on web element btn_details_tab
        self.do.click(self.btn_details_tab)
        return self

    def get_text_btn_details_tab(self):
        # This is the function to perform getText on web element btn_details_tab
        return self.do.get_text(self.btn_details_tab)

    def get_attribute_btn_details_tab(self, attribute):
        # This is the function to perform getAttribute on web element btn_details_tab
        return self.do.get_attribute(self.btn_details_tab, attribute)

    def is_text_lb_patient_card_heading(self, text):
        # This is the function to perform verifyElementText on web element lb_patient_card_heading
        return self.verify.is_text(self.lb_patient_card_heading, text)

    def is_present_lb_patient_card_heading(self):
        # This is the function to perform verifyIsElementPresent on web element lb_patient_card_heading
        return self.verify.is_present(self.lb_patient_card_heading)

    def is_text_lb_patient_name_label(self, text):
        # This is the function to perform verifyElementText on web element lb_patient_name_label
        return self.verify.is_text(self.lb_patient_name_label, text)

    def is_present_lb_patient_name_label(self):
        # This is the function to perform verifyIsElementPresent on web element lb_patient_name_label
        return self.verify.is_present(self.lb_patient_name_label)

    def is_text_lb_phone_label(self, text):
        # This is the function to perform verifyElementText on web element lb_phone_label
        return self.verify.is_text(self.lb_phone_label, text)

    def is_present_lb_phone_label(self):
        # This is the function to perform verifyIsElementPresent on web element lb_phone_label
        return self.verify.is_present(self.lb_phone_label)

    def is_text_link_email_link(self, text):
        # This is the function to perform verifyElementText on web element link_email_link
        return self.verify.is_text(self.link_email_link, text)

    def is_present_link_email_link(self):
        # This is the function to perform verifyIsElementPresent on web element link_email_link
        return self.verify.is_present(self.link_email_link)

    def is_text_lb_account_name_label(self, text):
        # This is the function to perform verifyElementText on web element lb_account_name_label
        return self.verify.is_text(self.lb_account_name_label, text)

    def is_present_lb_account_name_label(self):
        # This is the function to perform verifyIsElementPresent on web element lb_account_name_label
        return self.verify.is_present(self.lb_account_name_label)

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

    def is_present_btn_care_plan_menu_item(self):
        # This is the function to perform verifyIsElementPresent on web element btn_care_plan_menu_item
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_care_plan_menu_item, timeout=20000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_care_plan_menu_item)

    def is_text_btn_care_plan_menu_item(self, text):
        # This is the function to perform verifyElementText on web element btn_care_plan_menu_item
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_care_plan_menu_item, timeout=20000)
        # Using first locator chaining
        return self.verify.is_text(self.btn_care_plan_menu_item, text)

    def is_present_lb_patient_card_text(self):
        # This is the function to perform verifyIsElementPresent on web element lb_patient_card_text
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_patient_card_text, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.lb_patient_card_text)

    def is_present_btn_details_tab(self):
        # This is the function to perform verifyIsElementPresent on web element btn_details_tab
        return self.verify.is_present(self.btn_details_tab)

    def is_text_btn_details_tab(self, text):
        # This is the function to perform verifyElementText on web element btn_details_tab
        return self.verify.is_text(self.btn_details_tab, text)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

