from collab.ui.base.base_page_playwright import BasePagePlaywright


class PatientDetailPage(BasePagePlaywright):
    lb_account_name_heading = "css_selector|h1 lightning-formatted-text"
    btn_show_more_actions_button = "role|button[name='Show more actions']"
    tab_related_tab = "role|tab[name='Related']"
    tab_details_tab = "role|tab[name='Details']"
    div_care_plans_related_list = "css_selector|article:has-text('Care Plans')"
    btn_new_care_plan_button = "css_selector|article:has-text('Care Plans') button:has-text('New')"
    link_care_plan_link_dynamic_dynamic = "css_selector|article:has-text('Care Plans') a:has-text('{}')"
    mnu_create_care_plan_menu_item = "role|menuitem[name='Create Care Plan']"

    def __init__(self, page):
        super(PatientDetailPage, self).__init__(page)

    def get_text_lb_account_name_heading(self):
        # This is the function to perform getText on web element lb_account_name_heading
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_account_name_heading, timeout=30000)
        return self.do.get_text_first(self.lb_account_name_heading)

    def click_btn_show_more_actions_button(self):
        # This is the function to perform click on web element btn_show_more_actions_button
        self.do.click_first(self.btn_show_more_actions_button)
        return self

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

    def get_text_div_care_plans_related_list(self):
        # This is the function to perform getText on web element div_care_plans_related_list
        # Wait for element to be visible
        self.do.wait_for_visible(self.div_care_plans_related_list, timeout=30000)
        return self.do.get_text_first(self.div_care_plans_related_list)

    def click_btn_new_care_plan_button(self):
        # This is the function to perform click on web element btn_new_care_plan_button
        self.do.click_first(self.btn_new_care_plan_button)
        return self

    def click_link_care_plan_link_dynamic_dynamic(self, care_plan_name):
        # This is the function to perform click on web element link_care_plan_link_dynamic_dynamic
        self.do.click_first(self.link_care_plan_link_dynamic_dynamic.format(care_plan_name))
        return self

    def get_text_link_care_plan_link_dynamic_dynamic(self, care_plan_name):
        # This is the function to perform getText on web element link_care_plan_link_dynamic_dynamic
        # Wait for element to be visible
        self.do.wait_for_visible(self.link_care_plan_link_dynamic_dynamic.format(care_plan_name), timeout=30000)
        return self.do.get_text_first(self.link_care_plan_link_dynamic_dynamic.format(care_plan_name))

    def click_mnu_create_care_plan_menu_item(self):
        # This is the function to perform click on web element mnu_create_care_plan_menu_item
        self.do.click_first(self.mnu_create_care_plan_menu_item)
        return self

    def is_present_lb_account_name_heading(self):
        # This is the function to perform verifyIsElementPresent on web element lb_account_name_heading
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_account_name_heading, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.lb_account_name_heading)

    def is_text_lb_account_name_heading(self, text):
        # This is the function to perform verifyElementText on web element lb_account_name_heading
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_account_name_heading, timeout=30000)
        # Using first locator chaining
        return self.verify.is_text(self.lb_account_name_heading, text)

    def is_present_btn_show_more_actions_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_show_more_actions_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_show_more_actions_button, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_show_more_actions_button)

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

    def is_present_div_care_plans_related_list(self):
        # This is the function to perform verifyIsElementPresent on web element div_care_plans_related_list
        # Wait for element to be visible
        self.do.wait_for_visible(self.div_care_plans_related_list, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.div_care_plans_related_list)

    def is_present_btn_new_care_plan_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_new_care_plan_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_new_care_plan_button, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_new_care_plan_button)

    def is_present_link_care_plan_link_dynamic_dynamic(self, care_plan_name):
        # This is the function to perform verifyIsElementPresent on web element link_care_plan_link_dynamic_dynamic
        # Wait for element to be visible
        self.do.wait_for_visible(self.link_care_plan_link_dynamic_dynamic.format(care_plan_name), timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.link_care_plan_link_dynamic_dynamic.format(care_plan_name))

    def is_text_link_care_plan_link_dynamic_dynamic(self, text, care_plan_name):
        # This is the function to perform verifyElementText on web element link_care_plan_link_dynamic_dynamic
        # Wait for element to be visible
        self.do.wait_for_visible(self.link_care_plan_link_dynamic_dynamic.format(care_plan_name), timeout=30000)
        # Using first locator chaining
        return self.verify.is_text(self.link_care_plan_link_dynamic_dynamic.format(care_plan_name), text)

    def is_present_mnu_create_care_plan_menu_item(self):
        # This is the function to perform verifyIsElementPresent on web element mnu_create_care_plan_menu_item
        # Wait for element to be visible
        self.do.wait_for_visible(self.mnu_create_care_plan_menu_item, timeout=15000)
        # Using first locator chaining
        return self.verify.is_present(self.mnu_create_care_plan_menu_item)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

