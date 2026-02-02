from collab.ui.base.base_page_playwright import BasePagePlaywright


class AppLauncherDialogPage(BasePagePlaywright):
    lb_app_launcher_heading = "role|heading[name='App Launcher']"
    cmb_search_apps_combobox = "role|combobox[name='Search apps and items...']"
    btn_close_button = "role|button[name='Close']"
    btn_view_all_button = "role|button[name='View All Applications']"
    opt_app_option_dynamic_dynamic = "role|option[name='{}']"

    def __init__(self, page):
        super(AppLauncherDialogPage, self).__init__(page)

    def get_text_lb_app_launcher_heading(self):
        # This is the function to perform getText on web element lb_app_launcher_heading
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_app_launcher_heading, timeout=30000)
        return self.do.get_text(self.lb_app_launcher_heading)

    def click_cmb_search_apps_combobox(self):
        # This is the function to perform click on web element cmb_search_apps_combobox
        self.do.click_first(self.cmb_search_apps_combobox)
        return self

    def type_and_select_cmb_search_apps_combobox(self, text):
        # This is the function to perform typeAndSelect on web element cmb_search_apps_combobox
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_search_apps_combobox, timeout=30000)
        # Using first locator chaining
        self.do.type_and_select(self.cmb_search_apps_combobox, text)
        return self

    def get_selected_option_text_cmb_search_apps_combobox(self):
        # This is the function to perform getSelectedOption on web element cmb_search_apps_combobox
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_search_apps_combobox, timeout=30000)
        # Using first locator chaining
        return self.do.get_selected_option_text(self.cmb_search_apps_combobox)

    def click_btn_close_button(self):
        # This is the function to perform click on web element btn_close_button
        self.do.click_first(self.btn_close_button)
        return self

    def click_btn_view_all_button(self):
        # This is the function to perform click on web element btn_view_all_button
        self.do.click(self.btn_view_all_button)
        return self

    def click_opt_app_option_dynamic_dynamic(self, app_name):
        # This is the function to perform click on web element opt_app_option_dynamic_dynamic
        self.do.click_first(self.opt_app_option_dynamic_dynamic.format(app_name))
        return self

    def get_text_opt_app_option_dynamic_dynamic(self, app_name):
        # This is the function to perform getText on web element opt_app_option_dynamic_dynamic
        # Wait for element to be visible
        self.do.wait_for_visible(self.opt_app_option_dynamic_dynamic.format(app_name), timeout=30000)
        return self.do.get_text_first(self.opt_app_option_dynamic_dynamic.format(app_name))

    def is_present_lb_app_launcher_heading(self):
        # This is the function to perform verifyIsElementPresent on web element lb_app_launcher_heading
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_app_launcher_heading, timeout=30000)
        return self.verify.is_present(self.lb_app_launcher_heading)

    def is_text_lb_app_launcher_heading(self, text):
        # This is the function to perform verifyElementText on web element lb_app_launcher_heading
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_app_launcher_heading, timeout=30000)
        return self.verify.is_text(self.lb_app_launcher_heading, text)

    def is_present_cmb_search_apps_combobox(self):
        # This is the function to perform verifyIsElementPresent on web element cmb_search_apps_combobox
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_search_apps_combobox, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.cmb_search_apps_combobox)

    def is_present_btn_close_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_close_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_close_button, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_close_button)

    def is_present_btn_view_all_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_view_all_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_view_all_button, timeout=30000)
        return self.verify.is_present(self.btn_view_all_button)

    def is_present_opt_app_option_dynamic_dynamic(self, app_name):
        # This is the function to perform verifyIsElementPresent on web element opt_app_option_dynamic_dynamic
        # Wait for element to be visible
        self.do.wait_for_visible(self.opt_app_option_dynamic_dynamic.format(app_name), timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.opt_app_option_dynamic_dynamic.format(app_name))


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

