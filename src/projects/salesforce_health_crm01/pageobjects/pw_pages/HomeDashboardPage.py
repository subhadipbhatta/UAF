from collab.ui.base.base_page_playwright import BasePagePlaywright


class HomeDashboardPage(BasePagePlaywright):
    btn_search_button = "role|button[name='Search']"
    btn_app_launcher_button = "role|button[name='App Launcher']"
    link_home_nav_link = "role|link[name='Home']"
    btn_global_actions_button = "role|button[name='Global Actions']"
    btn_setup_button = "role|button[name='Setup']"
    btn_notifications_button = "role|button[name='Notifications']"
    btn_view_profile_button = "role|button[name='View profile']"
    lb_welcome_heading = "css_selector|h2:has-text('Welcome')"

    def __init__(self, page):
        super(HomeDashboardPage, self).__init__(page)

    def click_btn_search_button(self):
        # This is the function to perform click on web element btn_search_button
        self.do.click_first(self.btn_search_button)
        return self

    def click_btn_app_launcher_button(self):
        # This is the function to perform click on web element btn_app_launcher_button
        self.do.click_first(self.btn_app_launcher_button)
        return self

    def click_link_home_nav_link(self):
        # This is the function to perform click on web element link_home_nav_link
        self.do.click_first(self.link_home_nav_link)
        return self

    def get_text_link_home_nav_link(self):
        # This is the function to perform getText on web element link_home_nav_link
        # Wait for element to be visible
        self.do.wait_for_visible(self.link_home_nav_link, timeout=30000)
        return self.do.get_text_first(self.link_home_nav_link)

    def click_btn_global_actions_button(self):
        # This is the function to perform click on web element btn_global_actions_button
        self.do.click_first(self.btn_global_actions_button)
        return self

    def click_btn_setup_button(self):
        # This is the function to perform click on web element btn_setup_button
        self.do.click_first(self.btn_setup_button)
        return self

    def click_btn_notifications_button(self):
        # This is the function to perform click on web element btn_notifications_button
        self.do.click_first(self.btn_notifications_button)
        return self

    def click_btn_view_profile_button(self):
        # This is the function to perform click on web element btn_view_profile_button
        self.do.click_first(self.btn_view_profile_button)
        return self

    def get_text_lb_welcome_heading(self):
        # This is the function to perform getText on web element lb_welcome_heading
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_welcome_heading, timeout=30000)
        return self.do.get_text_first(self.lb_welcome_heading)

    def is_present_btn_search_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_search_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_search_button, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_search_button)

    def is_present_btn_app_launcher_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_app_launcher_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_app_launcher_button, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_app_launcher_button)

    def is_present_link_home_nav_link(self):
        # This is the function to perform verifyIsElementPresent on web element link_home_nav_link
        # Wait for element to be visible
        self.do.wait_for_visible(self.link_home_nav_link, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.link_home_nav_link)

    def is_present_btn_global_actions_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_global_actions_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_global_actions_button, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_global_actions_button)

    def is_present_btn_setup_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_setup_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_setup_button, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_setup_button)

    def is_present_btn_notifications_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_notifications_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_notifications_button, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_notifications_button)

    def is_present_btn_view_profile_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_view_profile_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_view_profile_button, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_view_profile_button)

    def is_present_lb_welcome_heading(self):
        # This is the function to perform verifyIsElementPresent on web element lb_welcome_heading
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_welcome_heading, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.lb_welcome_heading)

    def is_text_lb_welcome_heading(self, text):
        # This is the function to perform verifyElementText on web element lb_welcome_heading
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_welcome_heading, timeout=30000)
        # Using first locator chaining
        return self.verify.is_text(self.lb_welcome_heading, text)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

