from collab.ui.base.base_page_playwright import BasePagePlaywright


class AccountsListPage(BasePagePlaywright):
    btn_new_button = "role|button[name='New']"
    tb_search_box = "role|searchbox[name='Search this list...']"
    link_account_link_dynamic_dynamic = "role|link[name='{}']"
    btn_refresh_button = "role|button[name='Refresh']"

    def __init__(self, page):
        super(AccountsListPage, self).__init__(page)

    def click_btn_new_button(self):
        # This is the function to perform click on web element btn_new_button
        self.do.click(self.btn_new_button)
        return self

    def get_text_btn_new_button(self):
        # This is the function to perform getText on web element btn_new_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_new_button, timeout=30000)
        return self.do.get_text(self.btn_new_button)

    def get_attribute_btn_new_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_new_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_new_button, timeout=30000)
        return self.do.get_attribute(self.btn_new_button, attribute)

    def input_text_tb_search_box(self, text):
        # This is the function to perform setText on web element tb_search_box
        self.do.input_text(self.tb_search_box, text)
        return self

    def get_value_tb_search_box(self):
        # This is the function to perform getValue on web element tb_search_box
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_search_box, timeout=30000)
        return self.do.get_value(self.tb_search_box)

    def clear_value_tb_search_box(self):
        # This is the function to perform clearText on web element tb_search_box
        self.do.clear_value(self.tb_search_box)
        return self

    def get_attribute_tb_search_box(self, attribute):
        # This is the function to perform getAttribute on web element tb_search_box
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_search_box, timeout=30000)
        return self.do.get_attribute(self.tb_search_box, attribute)

    def click_link_account_link_dynamic_dynamic(self, account_name):
        # This is the function to perform click on web element link_account_link_dynamic_dynamic
        self.do.click_first(self.link_account_link_dynamic_dynamic.format(account_name))
        return self

    def get_text_link_account_link_dynamic_dynamic(self, account_name):
        # This is the function to perform getText on web element link_account_link_dynamic_dynamic
        # Wait for element to be visible
        self.do.wait_for_visible(self.link_account_link_dynamic_dynamic.format(account_name), timeout=30000)
        return self.do.get_text_first(self.link_account_link_dynamic_dynamic.format(account_name))

    def click_btn_refresh_button(self):
        # This is the function to perform click on web element btn_refresh_button
        self.do.click(self.btn_refresh_button)
        return self

    def get_attribute_btn_refresh_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_refresh_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_refresh_button, timeout=30000)
        return self.do.get_attribute(self.btn_refresh_button, attribute)

    def is_present_btn_new_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_new_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_new_button, timeout=30000)
        return self.verify.is_present(self.btn_new_button)

    def is_text_btn_new_button(self, text):
        # This is the function to perform verifyElementText on web element btn_new_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_new_button, timeout=30000)
        return self.verify.is_text(self.btn_new_button, text)

    def is_present_tb_search_box(self):
        # This is the function to perform verifyIsElementPresent on web element tb_search_box
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_search_box, timeout=30000)
        return self.verify.is_present(self.tb_search_box)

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

    def is_present_btn_refresh_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_refresh_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_refresh_button, timeout=30000)
        return self.verify.is_present(self.btn_refresh_button)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

