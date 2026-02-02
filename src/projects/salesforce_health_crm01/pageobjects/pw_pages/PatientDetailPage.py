from collab.ui.base.base_page_playwright import BasePagePlaywright


class PatientDetailPage(BasePagePlaywright):
    lb_patient_name_heading = "css_selector|records-entity-label + slot lightning-formatted-name, slot[name='primaryField'] lightning-formatted-text, h1 lightning-formatted-name"
    lb_record_type_label = "css_selector|h1 span:has-text('Person Account')"
    btn_follow_button = "role|button[name='Follow']"
    btn_verify_patient_identity_button = "role|button[name='Verify Patient Identity']"
    btn_enroll_in_program_button = "role|button[name='Enroll in Program']"
    btn_new_household_member_button = "role|button[name='New Household Member']"
    btn_show_more_actions_button = "role|button[name='Show more actions']"
    link_phone_link = "css_selector|a[href^='tel:']"
    link_email_link = "css_selector|a[href^='mailto:']"
    tab_related_tab = "role|tab[name='Related']"
    tab_details_tab = "role|tab[name='Details']"
    btn_cases_new_button = "css_selector|article:has-text('Cases') button:has-text('New')"
    btn_opportunities_new_button = "css_selector|article:has-text('Opportunities') button:has-text('New')"
    mnu_edit_menu_item = "role|menuitem[name='Edit']"
    mnu_delete_menu_item = "role|menuitem[name='Delete']"
    tab_activity_tab = "role|tab[name='Activity']"
    tab_chatter_tab = "role|tab[name='Chatter']"
    lb_success_toast = "css_selector|div[class*='toastMessage']"

    def __init__(self, page):
        super(PatientDetailPage, self).__init__(page)

    def get_text_lb_patient_name_heading(self):
        # This is the function to perform getText on web element lb_patient_name_heading
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_patient_name_heading, timeout=30000)
        return self.do.get_text_first(self.lb_patient_name_heading)

    def get_text_lb_record_type_label(self):
        # This is the function to perform getText on web element lb_record_type_label
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_record_type_label, timeout=30000)
        return self.do.get_text_first(self.lb_record_type_label)

    def click_btn_follow_button(self):
        # This is the function to perform click on web element btn_follow_button
        self.do.click_first(self.btn_follow_button)
        return self

    def click_btn_verify_patient_identity_button(self):
        # This is the function to perform click on web element btn_verify_patient_identity_button
        self.do.click_first(self.btn_verify_patient_identity_button)
        return self

    def click_btn_enroll_in_program_button(self):
        # This is the function to perform click on web element btn_enroll_in_program_button
        self.do.click_first(self.btn_enroll_in_program_button)
        return self

    def click_btn_new_household_member_button(self):
        # This is the function to perform click on web element btn_new_household_member_button
        self.do.click_first(self.btn_new_household_member_button)
        return self

    def click_btn_show_more_actions_button(self):
        # This is the function to perform click on web element btn_show_more_actions_button
        self.do.click_first(self.btn_show_more_actions_button)
        return self

    def click_link_phone_link(self):
        # This is the function to perform click on web element link_phone_link
        self.do.click_first(self.link_phone_link)
        return self

    def get_text_link_phone_link(self):
        # This is the function to perform getText on web element link_phone_link
        # Wait for element to be visible
        self.do.wait_for_visible(self.link_phone_link, timeout=30000)
        return self.do.get_text_first(self.link_phone_link)

    def click_link_email_link(self):
        # This is the function to perform click on web element link_email_link
        self.do.click_first(self.link_email_link)
        return self

    def get_text_link_email_link(self):
        # This is the function to perform getText on web element link_email_link
        # Wait for element to be visible
        self.do.wait_for_visible(self.link_email_link, timeout=30000)
        return self.do.get_text_first(self.link_email_link)

    def click_tab_related_tab(self):
        # This is the function to perform click on web element tab_related_tab
        self.do.click_first(self.tab_related_tab)
        return self

    def is_element_selected_tab_related_tab(self):
        # This is the function to perform isSelected on web element tab_related_tab
        # Wait for element to be visible
        self.do.wait_for_visible(self.tab_related_tab, timeout=30000)
        # Using first locator chaining
        return self.do.is_element_selected(self.tab_related_tab)

    def click_tab_details_tab(self):
        # This is the function to perform click on web element tab_details_tab
        self.do.click_first(self.tab_details_tab)
        return self

    def is_element_selected_tab_details_tab(self):
        # This is the function to perform isSelected on web element tab_details_tab
        # Wait for element to be visible
        self.do.wait_for_visible(self.tab_details_tab, timeout=30000)
        # Using first locator chaining
        return self.do.is_element_selected(self.tab_details_tab)

    def click_btn_cases_new_button(self):
        # This is the function to perform click on web element btn_cases_new_button
        self.do.click_first(self.btn_cases_new_button)
        return self

    def click_btn_opportunities_new_button(self):
        # This is the function to perform click on web element btn_opportunities_new_button
        self.do.click_first(self.btn_opportunities_new_button)
        return self

    def click_mnu_edit_menu_item(self):
        # This is the function to perform click on web element mnu_edit_menu_item
        self.do.click_first(self.mnu_edit_menu_item)
        return self

    def click_mnu_delete_menu_item(self):
        # This is the function to perform click on web element mnu_delete_menu_item
        self.do.click_first(self.mnu_delete_menu_item)
        return self

    def click_tab_activity_tab(self):
        # This is the function to perform click on web element tab_activity_tab
        self.do.click_first(self.tab_activity_tab)
        return self

    def is_element_selected_tab_activity_tab(self):
        # This is the function to perform isSelected on web element tab_activity_tab
        # Wait for element to be visible
        self.do.wait_for_visible(self.tab_activity_tab, timeout=30000)
        # Using first locator chaining
        return self.do.is_element_selected(self.tab_activity_tab)

    def click_tab_chatter_tab(self):
        # This is the function to perform click on web element tab_chatter_tab
        self.do.click_first(self.tab_chatter_tab)
        return self

    def is_element_selected_tab_chatter_tab(self):
        # This is the function to perform isSelected on web element tab_chatter_tab
        # Wait for element to be visible
        self.do.wait_for_visible(self.tab_chatter_tab, timeout=30000)
        # Using first locator chaining
        return self.do.is_element_selected(self.tab_chatter_tab)

    def get_text_lb_success_toast(self):
        # This is the function to perform getText on web element lb_success_toast
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_success_toast, timeout=15000)
        return self.do.get_text_first(self.lb_success_toast)

    def is_present_lb_patient_name_heading(self):
        # This is the function to perform verifyIsElementPresent on web element lb_patient_name_heading
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_patient_name_heading, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.lb_patient_name_heading)

    def is_text_lb_patient_name_heading(self, text):
        # This is the function to perform verifyElementText on web element lb_patient_name_heading
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_patient_name_heading, timeout=30000)
        # Using first locator chaining
        return self.verify.is_text(self.lb_patient_name_heading, text)

    def is_present_lb_record_type_label(self):
        # This is the function to perform verifyIsElementPresent on web element lb_record_type_label
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_record_type_label, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.lb_record_type_label)

    def is_text_lb_record_type_label(self, text):
        # This is the function to perform verifyElementText on web element lb_record_type_label
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_record_type_label, timeout=30000)
        # Using first locator chaining
        return self.verify.is_text(self.lb_record_type_label, text)

    def is_present_btn_follow_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_follow_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_follow_button, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_follow_button)

    def is_present_btn_verify_patient_identity_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_verify_patient_identity_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_verify_patient_identity_button, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_verify_patient_identity_button)

    def is_present_btn_enroll_in_program_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_enroll_in_program_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_enroll_in_program_button, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_enroll_in_program_button)

    def is_present_btn_new_household_member_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_new_household_member_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_new_household_member_button, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_new_household_member_button)

    def is_present_btn_show_more_actions_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_show_more_actions_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_show_more_actions_button, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_show_more_actions_button)

    def is_present_link_phone_link(self):
        # This is the function to perform verifyIsElementPresent on web element link_phone_link
        # Wait for element to be visible
        self.do.wait_for_visible(self.link_phone_link, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.link_phone_link)

    def is_text_link_phone_link(self, text):
        # This is the function to perform verifyElementText on web element link_phone_link
        # Wait for element to be visible
        self.do.wait_for_visible(self.link_phone_link, timeout=30000)
        # Using first locator chaining
        return self.verify.is_text(self.link_phone_link, text)

    def is_present_link_email_link(self):
        # This is the function to perform verifyIsElementPresent on web element link_email_link
        # Wait for element to be visible
        self.do.wait_for_visible(self.link_email_link, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.link_email_link)

    def is_text_link_email_link(self, text):
        # This is the function to perform verifyElementText on web element link_email_link
        # Wait for element to be visible
        self.do.wait_for_visible(self.link_email_link, timeout=30000)
        # Using first locator chaining
        return self.verify.is_text(self.link_email_link, text)

    def is_present_tab_related_tab(self):
        # This is the function to perform verifyIsElementPresent on web element tab_related_tab
        # Wait for element to be visible
        self.do.wait_for_visible(self.tab_related_tab, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.tab_related_tab)

    def is_selected_tab_related_tab(self):
        # This is the function to perform verifyIsSelected on web element tab_related_tab
        # Wait for element to be visible
        self.do.wait_for_visible(self.tab_related_tab, timeout=30000)
        # Using first locator chaining
        return self.verify.is_selected(self.tab_related_tab)

    def is_present_tab_details_tab(self):
        # This is the function to perform verifyIsElementPresent on web element tab_details_tab
        # Wait for element to be visible
        self.do.wait_for_visible(self.tab_details_tab, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.tab_details_tab)

    def is_selected_tab_details_tab(self):
        # This is the function to perform verifyIsSelected on web element tab_details_tab
        # Wait for element to be visible
        self.do.wait_for_visible(self.tab_details_tab, timeout=30000)
        # Using first locator chaining
        return self.verify.is_selected(self.tab_details_tab)

    def is_present_btn_cases_new_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_cases_new_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_cases_new_button, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_cases_new_button)

    def is_present_btn_opportunities_new_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_opportunities_new_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_opportunities_new_button, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_opportunities_new_button)

    def is_present_mnu_edit_menu_item(self):
        # This is the function to perform verifyIsElementPresent on web element mnu_edit_menu_item
        # Wait for element to be visible
        self.do.wait_for_visible(self.mnu_edit_menu_item, timeout=15000)
        # Using first locator chaining
        return self.verify.is_present(self.mnu_edit_menu_item)

    def is_present_mnu_delete_menu_item(self):
        # This is the function to perform verifyIsElementPresent on web element mnu_delete_menu_item
        # Wait for element to be visible
        self.do.wait_for_visible(self.mnu_delete_menu_item, timeout=15000)
        # Using first locator chaining
        return self.verify.is_present(self.mnu_delete_menu_item)

    def is_present_tab_activity_tab(self):
        # This is the function to perform verifyIsElementPresent on web element tab_activity_tab
        # Wait for element to be visible
        self.do.wait_for_visible(self.tab_activity_tab, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.tab_activity_tab)

    def is_selected_tab_activity_tab(self):
        # This is the function to perform verifyIsSelected on web element tab_activity_tab
        # Wait for element to be visible
        self.do.wait_for_visible(self.tab_activity_tab, timeout=30000)
        # Using first locator chaining
        return self.verify.is_selected(self.tab_activity_tab)

    def is_present_tab_chatter_tab(self):
        # This is the function to perform verifyIsElementPresent on web element tab_chatter_tab
        # Wait for element to be visible
        self.do.wait_for_visible(self.tab_chatter_tab, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.tab_chatter_tab)

    def is_selected_tab_chatter_tab(self):
        # This is the function to perform verifyIsSelected on web element tab_chatter_tab
        # Wait for element to be visible
        self.do.wait_for_visible(self.tab_chatter_tab, timeout=30000)
        # Using first locator chaining
        return self.verify.is_selected(self.tab_chatter_tab)

    def is_present_lb_success_toast(self):
        # This is the function to perform verifyIsElementPresent on web element lb_success_toast
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_success_toast, timeout=15000)
        # Using first locator chaining
        return self.verify.is_present(self.lb_success_toast)

    def is_text_lb_success_toast(self, text):
        # This is the function to perform verifyElementText on web element lb_success_toast
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_success_toast, timeout=15000)
        # Using first locator chaining
        return self.verify.is_text(self.lb_success_toast, text)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

