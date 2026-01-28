from collab.ui.base.base_page_playwright import BasePagePlaywright


class PatientDetailPage(BasePagePlaywright):
    lb_account_name_heading = "role|heading[name='Account John Doe'][level='1']"
    btn_show_more_actions_button = "role|button[name='Show more actions']"
    btn_related_tab = "role|tab[name='Related']"
    btn_details_tab = "role|tab[name='Details']"

    def __init__(self, page):
        super(PatientDetailPage, self).__init__(page)

    def get_text_lb_account_name_heading(self):
        # This is the function to perform getText on web element lb_account_name_heading
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_account_name_heading, timeout=30000)
        return self.do.get_text(self.lb_account_name_heading)

    def click_btn_show_more_actions_button(self):
        # This is the function to perform click on web element btn_show_more_actions_button
        self.do.click(self.btn_show_more_actions_button)
        return self

    def get_attribute_btn_show_more_actions_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_show_more_actions_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_show_more_actions_button, timeout=30000)
        return self.do.get_attribute(self.btn_show_more_actions_button, attribute)

    def click_btn_related_tab(self):
        # This is the function to perform click on web element btn_related_tab
        self.do.click(self.btn_related_tab)
        return self

    def click_btn_details_tab(self):
        # This is the function to perform click on web element btn_details_tab
        self.do.click(self.btn_details_tab)
        return self

    def is_present_lb_account_name_heading(self):
        # This is the function to perform verifyIsElementPresent on web element lb_account_name_heading
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_account_name_heading, timeout=30000)
        return self.verify.is_present(self.lb_account_name_heading)

    def is_text_lb_account_name_heading(self, text):
        # This is the function to perform verifyElementText on web element lb_account_name_heading
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_account_name_heading, timeout=30000)
        return self.verify.is_text(self.lb_account_name_heading, text)

    def is_present_btn_show_more_actions_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_show_more_actions_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_show_more_actions_button, timeout=30000)
        return self.verify.is_present(self.btn_show_more_actions_button)

    def is_present_btn_related_tab(self):
        # This is the function to perform verifyIsElementPresent on web element btn_related_tab
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_related_tab, timeout=30000)
        return self.verify.is_present(self.btn_related_tab)

    def is_present_btn_details_tab(self):
        # This is the function to perform verifyIsElementPresent on web element btn_details_tab
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_details_tab, timeout=30000)
        return self.verify.is_present(self.btn_details_tab)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

