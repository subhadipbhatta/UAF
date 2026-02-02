from collab.ui.base.base_page_playwright import BasePagePlaywright


class AccountsListPage(BasePagePlaywright):
    lb_accounts_heading = "role|heading[name='Accounts']"
    btn_new_button = "role|button[name='New']"
    tb_search_list_searchbox = "role|searchbox[name='Search this list...']"
    btn_refresh_button = "role|button[name='Refresh']"
    btn_list_view_controls_button = "role|button[name='List View Controls']"
    btn_select_list_display_button = "role|button[name='Select list display']"
    lb_recently_viewed_status = "role|status[name='Recently Viewed']"
    link_account_link_dynamic_dynamic = "role|link[name='{}']"

    def __init__(self, page):
        super(AccountsListPage, self).__init__(page)

    def get_text_lb_accounts_heading(self):
        # This is the function to perform getText on web element lb_accounts_heading
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_accounts_heading, timeout=30000)
        return self.do.get_text_first(self.lb_accounts_heading)

    def click_btn_new_button(self):
        # This is the function to perform click on web element btn_new_button
        self.do.click_first(self.btn_new_button)
        return self

    def get_text_btn_new_button(self):
        # This is the function to perform getText on web element btn_new_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_new_button, timeout=30000)
        return self.do.get_text_first(self.btn_new_button)

    def get_attribute_btn_new_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_new_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_new_button, timeout=30000)
        # Using first locator chaining
        return self.do.get_attribute(self.btn_new_button, attribute)

    def input_text_tb_search_list_searchbox(self, text):
        # This is the function to perform setText on web element tb_search_list_searchbox
        # Using first locator chaining
        self.do.input_text(self.tb_search_list_searchbox, text)
        return self

    def get_value_tb_search_list_searchbox(self):
        # This is the function to perform getValue on web element tb_search_list_searchbox
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_search_list_searchbox, timeout=30000)
        # Using first locator chaining
        return self.do.get_value(self.tb_search_list_searchbox)

    def clear_value_tb_search_list_searchbox(self):
        # This is the function to perform clearText on web element tb_search_list_searchbox
        # Using first locator chaining
        self.do.clear_value(self.tb_search_list_searchbox)
        return self

    def click_btn_refresh_button(self):
        # This is the function to perform click on web element btn_refresh_button
        self.do.click_first(self.btn_refresh_button)
        return self

    def click_btn_list_view_controls_button(self):
        # This is the function to perform click on web element btn_list_view_controls_button
        self.do.click_first(self.btn_list_view_controls_button)
        return self

    def click_btn_select_list_display_button(self):
        # This is the function to perform click on web element btn_select_list_display_button
        self.do.click_first(self.btn_select_list_display_button)
        return self

    def get_text_lb_recently_viewed_status(self):
        # This is the function to perform getText on web element lb_recently_viewed_status
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_recently_viewed_status, timeout=30000)
        return self.do.get_text_first(self.lb_recently_viewed_status)

    def click_link_account_link_dynamic_dynamic(self, account_name):
        # This is the function to perform click on web element link_account_link_dynamic_dynamic
        self.do.click_first(self.link_account_link_dynamic_dynamic.format(account_name))
        return self

    def get_text_link_account_link_dynamic_dynamic(self, account_name):
        # This is the function to perform getText on web element link_account_link_dynamic_dynamic
        # Wait for element to be visible
        self.do.wait_for_visible(self.link_account_link_dynamic_dynamic.format(account_name), timeout=30000)
        return self.do.get_text_first(self.link_account_link_dynamic_dynamic.format(account_name))

    def is_present_lb_accounts_heading(self):
        # This is the function to perform verifyIsElementPresent on web element lb_accounts_heading
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_accounts_heading, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.lb_accounts_heading)

    def is_text_lb_accounts_heading(self, text):
        # This is the function to perform verifyElementText on web element lb_accounts_heading
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_accounts_heading, timeout=30000)
        # Using first locator chaining
        return self.verify.is_text(self.lb_accounts_heading, text)

    def is_present_btn_new_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_new_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_new_button, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_new_button)

    def is_text_btn_new_button(self, text):
        # This is the function to perform verifyElementText on web element btn_new_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_new_button, timeout=30000)
        # Using first locator chaining
        return self.verify.is_text(self.btn_new_button, text)

    def is_present_tb_search_list_searchbox(self):
        # This is the function to perform verifyIsElementPresent on web element tb_search_list_searchbox
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_search_list_searchbox, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.tb_search_list_searchbox)

    def is_present_btn_refresh_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_refresh_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_refresh_button, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_refresh_button)

    def is_present_btn_list_view_controls_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_list_view_controls_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_list_view_controls_button, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_list_view_controls_button)

    def is_present_btn_select_list_display_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_select_list_display_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_select_list_display_button, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_select_list_display_button)

    def is_present_lb_recently_viewed_status(self):
        # This is the function to perform verifyIsElementPresent on web element lb_recently_viewed_status
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_recently_viewed_status, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.lb_recently_viewed_status)

    def is_text_lb_recently_viewed_status(self, text):
        # This is the function to perform verifyElementText on web element lb_recently_viewed_status
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_recently_viewed_status, timeout=30000)
        # Using first locator chaining
        return self.verify.is_text(self.lb_recently_viewed_status, text)

    def is_present_link_account_link_dynamic_dynamic(self, account_name):
        # This is the function to perform verifyIsElementPresent on web element link_account_link_dynamic_dynamic
        # Wait for element to be visible
        self.do.wait_for_visible(self.link_account_link_dynamic_dynamic.format(account_name), timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.link_account_link_dynamic_dynamic.format(account_name))

    def is_text_link_account_link_dynamic_dynamic(self, text, account_name):
        # This is the function to perform verifyElementText on web element link_account_link_dynamic_dynamic
        # Wait for element to be visible
        self.do.wait_for_visible(self.link_account_link_dynamic_dynamic.format(account_name), timeout=30000)
        # Using first locator chaining
        return self.verify.is_text(self.link_account_link_dynamic_dynamic.format(account_name), text)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

