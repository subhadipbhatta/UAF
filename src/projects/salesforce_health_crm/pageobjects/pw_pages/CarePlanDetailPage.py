from collab.ui.base.base_page_playwright import BasePagePlaywright


class CarePlanDetailPage(BasePagePlaywright):
    lb_care_plan_name_heading = "css_selector|h1 lightning-formatted-text"
    lb_status_field_value = "css_selector|p:has-text('Status') + p"
    tab_details_tab = "role|tab[name='Details']"
    tab_related_tab = "role|tab[name='Related']"
    btn_edit_button = "role|button[name='Edit']"
    div_care_activities_section = "css_selector|article:has-text('Care Activities')"
    btn_new_care_activity_button = "css_selector|article:has-text('Care Activities') button:has-text('New')"
    link_care_activity_link_dynamic_dynamic = "css_selector|article:has-text('Care Activities') a:has-text('{}')"
    btn_show_more_actions_button = "role|button[name='Show more actions']"

    def __init__(self, page):
        super(CarePlanDetailPage, self).__init__(page)

    def get_text_lb_care_plan_name_heading(self):
        # This is the function to perform getText on web element lb_care_plan_name_heading
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_care_plan_name_heading, timeout=30000)
        return self.do.get_text_first(self.lb_care_plan_name_heading)

    def get_text_lb_status_field_value(self):
        # This is the function to perform getText on web element lb_status_field_value
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_status_field_value, timeout=30000)
        return self.do.get_text_first(self.lb_status_field_value)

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

    def click_btn_edit_button(self):
        # This is the function to perform click on web element btn_edit_button
        self.do.click_first(self.btn_edit_button)
        return self

    def get_text_div_care_activities_section(self):
        # This is the function to perform getText on web element div_care_activities_section
        # Wait for element to be visible
        self.do.wait_for_visible(self.div_care_activities_section, timeout=30000)
        return self.do.get_text_first(self.div_care_activities_section)

    def click_btn_new_care_activity_button(self):
        # This is the function to perform click on web element btn_new_care_activity_button
        self.do.click_first(self.btn_new_care_activity_button)
        return self

    def click_link_care_activity_link_dynamic_dynamic(self, activity_name):
        # This is the function to perform click on web element link_care_activity_link_dynamic_dynamic
        self.do.click_first(self.link_care_activity_link_dynamic_dynamic.format(activity_name))
        return self

    def get_text_link_care_activity_link_dynamic_dynamic(self, activity_name):
        # This is the function to perform getText on web element link_care_activity_link_dynamic_dynamic
        # Wait for element to be visible
        self.do.wait_for_visible(self.link_care_activity_link_dynamic_dynamic.format(activity_name), timeout=30000)
        return self.do.get_text_first(self.link_care_activity_link_dynamic_dynamic.format(activity_name))

    def click_btn_show_more_actions_button(self):
        # This is the function to perform click on web element btn_show_more_actions_button
        self.do.click_first(self.btn_show_more_actions_button)
        return self

    def is_present_lb_care_plan_name_heading(self):
        # This is the function to perform verifyIsElementPresent on web element lb_care_plan_name_heading
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_care_plan_name_heading, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.lb_care_plan_name_heading)

    def is_text_lb_care_plan_name_heading(self, text):
        # This is the function to perform verifyElementText on web element lb_care_plan_name_heading
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_care_plan_name_heading, timeout=30000)
        # Using first locator chaining
        return self.verify.is_text(self.lb_care_plan_name_heading, text)

    def is_present_lb_status_field_value(self):
        # This is the function to perform verifyIsElementPresent on web element lb_status_field_value
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_status_field_value, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.lb_status_field_value)

    def is_text_lb_status_field_value(self, text):
        # This is the function to perform verifyElementText on web element lb_status_field_value
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_status_field_value, timeout=30000)
        # Using first locator chaining
        return self.verify.is_text(self.lb_status_field_value, text)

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

    def is_present_btn_edit_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_edit_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_edit_button, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_edit_button)

    def is_present_div_care_activities_section(self):
        # This is the function to perform verifyIsElementPresent on web element div_care_activities_section
        # Wait for element to be visible
        self.do.wait_for_visible(self.div_care_activities_section, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.div_care_activities_section)

    def is_present_btn_new_care_activity_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_new_care_activity_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_new_care_activity_button, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_new_care_activity_button)

    def is_present_link_care_activity_link_dynamic_dynamic(self, activity_name):
        # This is the function to perform verifyIsElementPresent on web element link_care_activity_link_dynamic_dynamic
        # Wait for element to be visible
        self.do.wait_for_visible(self.link_care_activity_link_dynamic_dynamic.format(activity_name), timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.link_care_activity_link_dynamic_dynamic.format(activity_name))

    def is_text_link_care_activity_link_dynamic_dynamic(self, text, activity_name):
        # This is the function to perform verifyElementText on web element link_care_activity_link_dynamic_dynamic
        # Wait for element to be visible
        self.do.wait_for_visible(self.link_care_activity_link_dynamic_dynamic.format(activity_name), timeout=30000)
        # Using first locator chaining
        return self.verify.is_text(self.link_care_activity_link_dynamic_dynamic.format(activity_name), text)

    def is_present_btn_show_more_actions_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_show_more_actions_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_show_more_actions_button, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_show_more_actions_button)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

