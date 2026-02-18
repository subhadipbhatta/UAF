from collab.ui.base.base_page_playwright import BasePagePlaywright


class SalesforceNavigation(BasePagePlaywright):
    btn_btn_app_launcher = "xpath|//button[contains(@class, 'appLauncher') or @title='App Launcher']"
    tb_tb_app_search = "xpath|//input[contains(@placeholder, 'Search apps')]"
    link_link_app_item_dynamic = "xpath|//mark[contains(text(), '{}')]/ancestor::a"
    link_link_opportunities_nav = "xpath|//a[@title='Opportunities' or .//span[text()='Opportunities']]"

    def __init__(self, page):
        super(SalesforceNavigation, self).__init__(page)

    def click_btn_btn_app_launcher(self):
        # This is the function to perform click on web element btn_btn_app_launcher
        self.do.click_first(self.btn_btn_app_launcher)
        return self

    def input_text_tb_tb_app_search(self, text):
        # This is the function to perform setText on web element tb_tb_app_search
        # Using first locator chaining
        self.do.input_text(self.tb_tb_app_search, text)
        return self

    def clear_value_tb_tb_app_search(self):
        # This is the function to perform clearText on web element tb_tb_app_search
        # Using first locator chaining
        self.do.clear_value(self.tb_tb_app_search)
        return self

    def click_link_link_app_item_dynamic(self, app_name):
        # This is the function to perform click on web element link_link_app_item_dynamic
        self.do.click_first(self.link_link_app_item_dynamic.format(app_name))
        return self

    def click_link_link_opportunities_nav(self):
        # This is the function to perform click on web element link_link_opportunities_nav
        self.do.click_first(self.link_link_opportunities_nav)
        return self

    def is_present_btn_btn_app_launcher(self):
        # This is the function to perform verifyIsElementPresent on web element btn_btn_app_launcher
        # Using first locator chaining
        return self.verify.is_present(self.btn_btn_app_launcher)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

