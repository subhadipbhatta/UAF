from collab.ui.base.base_page_playwright import BasePagePlaywright


class HomeDashboardPage(BasePagePlaywright):
    btn_app_launcher_button = "role|button[name='App Launcher']"
    tb_global_search_box = "role|combobox[name='Search...']"
    link_accounts_nav_item = "role|link[name='Accounts']"
    link_home_nav_item = "role|link[name='Home']"
    div_recent_records_section = "css_selector|article:has-text('Recent Records')"
    link_recent_record_link_dynamic_dynamic = "css_selector|article:has-text('Recent Records') a:has-text('{}')"
    div_active_care_plans_widget = "css_selector|article:has-text('Active Care Plans')"
    link_care_plan_in_widget_dynamic_dynamic = "css_selector|article:has-text('Active Care Plans') a:has-text('{}')"

    def __init__(self, page):
        super(HomeDashboardPage, self).__init__(page)

    def click_btn_app_launcher_button(self):
        # This is the function to perform click on web element btn_app_launcher_button
        self.do.click_first(self.btn_app_launcher_button)
        return self

    def input_text_tb_global_search_box(self, text):
        # This is the function to perform setText on web element tb_global_search_box
        # Using first locator chaining
        self.do.input_text(self.tb_global_search_box, text)
        return self

    def get_value_tb_global_search_box(self):
        # This is the function to perform getValue on web element tb_global_search_box
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_global_search_box, timeout=30000)
        # Using first locator chaining
        return self.do.get_value(self.tb_global_search_box)

    def clear_value_tb_global_search_box(self):
        # This is the function to perform clearText on web element tb_global_search_box
        # Using first locator chaining
        self.do.clear_value(self.tb_global_search_box)
        return self

    def click_link_accounts_nav_item(self):
        # This is the function to perform click on web element link_accounts_nav_item
        self.do.click_first(self.link_accounts_nav_item)
        return self

    def get_text_link_accounts_nav_item(self):
        # This is the function to perform getText on web element link_accounts_nav_item
        # Wait for element to be visible
        self.do.wait_for_visible(self.link_accounts_nav_item, timeout=30000)
        return self.do.get_text_first(self.link_accounts_nav_item)

    def click_link_home_nav_item(self):
        # This is the function to perform click on web element link_home_nav_item
        self.do.click_first(self.link_home_nav_item)
        return self

    def get_text_link_home_nav_item(self):
        # This is the function to perform getText on web element link_home_nav_item
        # Wait for element to be visible
        self.do.wait_for_visible(self.link_home_nav_item, timeout=30000)
        return self.do.get_text_first(self.link_home_nav_item)

    def get_text_div_recent_records_section(self):
        # This is the function to perform getText on web element div_recent_records_section
        # Wait for element to be visible
        self.do.wait_for_visible(self.div_recent_records_section, timeout=30000)
        return self.do.get_text_first(self.div_recent_records_section)

    def click_link_recent_record_link_dynamic_dynamic(self, record_name):
        # This is the function to perform click on web element link_recent_record_link_dynamic_dynamic
        self.do.click_first(self.link_recent_record_link_dynamic_dynamic.format(record_name))
        return self

    def get_text_link_recent_record_link_dynamic_dynamic(self, record_name):
        # This is the function to perform getText on web element link_recent_record_link_dynamic_dynamic
        # Wait for element to be visible
        self.do.wait_for_visible(self.link_recent_record_link_dynamic_dynamic.format(record_name), timeout=30000)
        return self.do.get_text_first(self.link_recent_record_link_dynamic_dynamic.format(record_name))

    def get_text_div_active_care_plans_widget(self):
        # This is the function to perform getText on web element div_active_care_plans_widget
        # Wait for element to be visible
        self.do.wait_for_visible(self.div_active_care_plans_widget, timeout=30000)
        return self.do.get_text_first(self.div_active_care_plans_widget)

    def click_link_care_plan_in_widget_dynamic_dynamic(self, care_plan_name):
        # This is the function to perform click on web element link_care_plan_in_widget_dynamic_dynamic
        self.do.click_first(self.link_care_plan_in_widget_dynamic_dynamic.format(care_plan_name))
        return self

    def get_text_link_care_plan_in_widget_dynamic_dynamic(self, care_plan_name):
        # This is the function to perform getText on web element link_care_plan_in_widget_dynamic_dynamic
        # Wait for element to be visible
        self.do.wait_for_visible(self.link_care_plan_in_widget_dynamic_dynamic.format(care_plan_name), timeout=30000)
        return self.do.get_text_first(self.link_care_plan_in_widget_dynamic_dynamic.format(care_plan_name))

    def is_present_btn_app_launcher_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_app_launcher_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_app_launcher_button, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_app_launcher_button)

    def is_present_tb_global_search_box(self):
        # This is the function to perform verifyIsElementPresent on web element tb_global_search_box
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_global_search_box, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.tb_global_search_box)

    def is_present_link_accounts_nav_item(self):
        # This is the function to perform verifyIsElementPresent on web element link_accounts_nav_item
        # Wait for element to be visible
        self.do.wait_for_visible(self.link_accounts_nav_item, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.link_accounts_nav_item)

    def is_present_link_home_nav_item(self):
        # This is the function to perform verifyIsElementPresent on web element link_home_nav_item
        # Wait for element to be visible
        self.do.wait_for_visible(self.link_home_nav_item, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.link_home_nav_item)

    def is_present_div_recent_records_section(self):
        # This is the function to perform verifyIsElementPresent on web element div_recent_records_section
        # Wait for element to be visible
        self.do.wait_for_visible(self.div_recent_records_section, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.div_recent_records_section)

    def is_present_link_recent_record_link_dynamic_dynamic(self, record_name):
        # This is the function to perform verifyIsElementPresent on web element link_recent_record_link_dynamic_dynamic
        # Wait for element to be visible
        self.do.wait_for_visible(self.link_recent_record_link_dynamic_dynamic.format(record_name), timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.link_recent_record_link_dynamic_dynamic.format(record_name))

    def is_text_link_recent_record_link_dynamic_dynamic(self, text, record_name):
        # This is the function to perform verifyElementText on web element link_recent_record_link_dynamic_dynamic
        # Wait for element to be visible
        self.do.wait_for_visible(self.link_recent_record_link_dynamic_dynamic.format(record_name), timeout=30000)
        # Using first locator chaining
        return self.verify.is_text(self.link_recent_record_link_dynamic_dynamic.format(record_name), text)

    def is_present_div_active_care_plans_widget(self):
        # This is the function to perform verifyIsElementPresent on web element div_active_care_plans_widget
        # Wait for element to be visible
        self.do.wait_for_visible(self.div_active_care_plans_widget, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.div_active_care_plans_widget)

    def is_present_link_care_plan_in_widget_dynamic_dynamic(self, care_plan_name):
        # This is the function to perform verifyIsElementPresent on web element link_care_plan_in_widget_dynamic_dynamic
        # Wait for element to be visible
        self.do.wait_for_visible(self.link_care_plan_in_widget_dynamic_dynamic.format(care_plan_name), timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.link_care_plan_in_widget_dynamic_dynamic.format(care_plan_name))

    def is_text_link_care_plan_in_widget_dynamic_dynamic(self, text, care_plan_name):
        # This is the function to perform verifyElementText on web element link_care_plan_in_widget_dynamic_dynamic
        # Wait for element to be visible
        self.do.wait_for_visible(self.link_care_plan_in_widget_dynamic_dynamic.format(care_plan_name), timeout=30000)
        # Using first locator chaining
        return self.verify.is_text(self.link_care_plan_in_widget_dynamic_dynamic.format(care_plan_name), text)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

