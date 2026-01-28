from collab.ui.base.base_page_playwright import BasePagePlaywright


class CaseDetailPage(BasePagePlaywright):
    lb_case_heading_dynamic_dynamic = "role|heading[name='Case {}'][level='1']"
    btn_edit_button = "role|button[name='Edit']"
    btn_delete_button = "role|button[name='Delete']"
    btn_follow_button = "role|button[name='Follow']"
    btn_feed_tab = "role|tab[name='Feed']"
    btn_related_tab = "role|tab[name='Related']"
    btn_details_tab = "role|tab[name='Details']"
    btn_edit_status_button = "role|button[name='Edit Status']"
    btn_edit_priority_button = "role|button[name='Edit Priority']"

    def __init__(self, page):
        super(CaseDetailPage, self).__init__(page)

    def get_text_lb_case_heading_dynamic_dynamic(self, case_subject):
        # This is the function to perform getText on web element lb_case_heading_dynamic_dynamic
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_case_heading_dynamic_dynamic.format(case_subject), timeout=30000)
        return self.do.get_text(self.lb_case_heading_dynamic_dynamic.format(case_subject=case_subject))

    def click_btn_edit_button(self):
        # This is the function to perform click on web element btn_edit_button
        self.do.click(self.btn_edit_button)
        return self

    def get_attribute_btn_edit_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_edit_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_edit_button, timeout=30000)
        return self.do.get_attribute(self.btn_edit_button, attribute)

    def click_btn_delete_button(self):
        # This is the function to perform click on web element btn_delete_button
        self.do.click(self.btn_delete_button)
        return self

    def get_attribute_btn_delete_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_delete_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_delete_button, timeout=30000)
        return self.do.get_attribute(self.btn_delete_button, attribute)

    def click_btn_follow_button(self):
        # This is the function to perform click on web element btn_follow_button
        self.do.click(self.btn_follow_button)
        return self

    def get_text_btn_follow_button(self):
        # This is the function to perform getText on web element btn_follow_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_follow_button, timeout=30000)
        return self.do.get_text(self.btn_follow_button)

    def get_attribute_btn_follow_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_follow_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_follow_button, timeout=30000)
        return self.do.get_attribute(self.btn_follow_button, attribute)

    def click_btn_feed_tab(self):
        # This is the function to perform click on web element btn_feed_tab
        self.do.click(self.btn_feed_tab)
        return self

    def click_btn_related_tab(self):
        # This is the function to perform click on web element btn_related_tab
        self.do.click(self.btn_related_tab)
        return self

    def click_btn_details_tab(self):
        # This is the function to perform click on web element btn_details_tab
        self.do.click(self.btn_details_tab)
        return self

    def click_btn_edit_status_button(self):
        # This is the function to perform click on web element btn_edit_status_button
        self.do.click(self.btn_edit_status_button)
        return self

    def click_btn_edit_priority_button(self):
        # This is the function to perform click on web element btn_edit_priority_button
        self.do.click(self.btn_edit_priority_button)
        return self

    def is_present_lb_case_heading_dynamic_dynamic(self, case_subject):
        # This is the function to perform verifyIsElementPresent on web element lb_case_heading_dynamic_dynamic
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_case_heading_dynamic_dynamic.format(case_subject), timeout=30000)
        return self.verify.is_present(self.lb_case_heading_dynamic_dynamic.format(case_subject))

    def is_text_lb_case_heading_dynamic_dynamic(self, text, case_subject):
        # This is the function to perform verifyElementText on web element lb_case_heading_dynamic_dynamic
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_case_heading_dynamic_dynamic.format(case_subject), timeout=30000)
        return self.verify.is_text(self.lb_case_heading_dynamic_dynamic.format(case_subject), text)

    def is_present_btn_edit_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_edit_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_edit_button, timeout=30000)
        return self.verify.is_present(self.btn_edit_button)

    def is_present_btn_delete_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_delete_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_delete_button, timeout=30000)
        return self.verify.is_present(self.btn_delete_button)

    def is_present_btn_follow_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_follow_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_follow_button, timeout=30000)
        return self.verify.is_present(self.btn_follow_button)

    def is_present_btn_feed_tab(self):
        # This is the function to perform verifyIsElementPresent on web element btn_feed_tab
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_feed_tab, timeout=30000)
        return self.verify.is_present(self.btn_feed_tab)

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

    def is_present_btn_edit_status_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_edit_status_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_edit_status_button, timeout=30000)
        return self.verify.is_present(self.btn_edit_status_button)

    def is_present_btn_edit_priority_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_edit_priority_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_edit_priority_button, timeout=30000)
        return self.verify.is_present(self.btn_edit_priority_button)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

