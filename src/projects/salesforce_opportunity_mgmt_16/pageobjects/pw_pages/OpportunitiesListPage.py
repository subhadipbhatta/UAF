from collab.ui.base.base_page_playwright import BasePagePlaywright


class OpportunitiesListPage(BasePagePlaywright):
    btn_btn_new = "css_selector|button[name='New']"
    lb_heading_opportunities = "css_selector|h1:has-text('Opportunities')"
    tb_tb_search_list = "css_selector|input[placeholder='Search this list...']"
    btn_btn_refresh = "css_selector|button[title='Refresh']"
    link_link_opportunity_name_dynamic = "css_selector|a[title='{}']"

    def __init__(self, page):
        super(OpportunitiesListPage, self).__init__(page)

    def click_btn_btn_new(self):
        # This is the function to perform click on web element btn_btn_new
        self.do.click_first(self.btn_btn_new)
        return self

    def get_text_lb_heading_opportunities(self):
        # This is the function to perform getText on web element lb_heading_opportunities
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_heading_opportunities, timeout=30000)
        return self.do.get_text_first(self.lb_heading_opportunities)

    def input_text_tb_tb_search_list(self, text):
        # This is the function to perform setText on web element tb_tb_search_list
        # Using first locator chaining
        self.do.input_text(self.tb_tb_search_list, text)
        return self

    def get_value_tb_tb_search_list(self):
        # This is the function to perform getValue on web element tb_tb_search_list
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_tb_search_list, timeout=30000)
        # Using first locator chaining
        return self.do.get_value(self.tb_tb_search_list)

    def clear_value_tb_tb_search_list(self):
        # This is the function to perform clearText on web element tb_tb_search_list
        # Using first locator chaining
        self.do.clear_value(self.tb_tb_search_list)
        return self

    def click_btn_btn_refresh(self):
        # This is the function to perform click on web element btn_btn_refresh
        self.do.click_first(self.btn_btn_refresh)
        return self

    def click_link_link_opportunity_name_dynamic(self, opportunity_name):
        # This is the function to perform click on web element link_link_opportunity_name_dynamic
        self.do.click_first(self.link_link_opportunity_name_dynamic.format(opportunity_name))
        return self

    def get_text_link_link_opportunity_name_dynamic(self, opportunity_name):
        # This is the function to perform getText on web element link_link_opportunity_name_dynamic
        # Wait for element to be visible
        self.do.wait_for_visible(self.link_link_opportunity_name_dynamic.format(opportunity_name), timeout=30000)
        return self.do.get_text_first(self.link_link_opportunity_name_dynamic.format(opportunity_name))

    def is_present_btn_btn_new(self):
        # This is the function to perform verifyIsElementPresent on web element btn_btn_new
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_btn_new, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_btn_new)

    def is_present_lb_heading_opportunities(self):
        # This is the function to perform verifyIsElementPresent on web element lb_heading_opportunities
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_heading_opportunities, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.lb_heading_opportunities)

    def is_present_tb_tb_search_list(self):
        # This is the function to perform verifyIsElementPresent on web element tb_tb_search_list
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_tb_search_list, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.tb_tb_search_list)

    def is_present_btn_btn_refresh(self):
        # This is the function to perform verifyIsElementPresent on web element btn_btn_refresh
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_btn_refresh, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_btn_refresh)

    def is_present_link_link_opportunity_name_dynamic(self, opportunity_name):
        # This is the function to perform verifyIsElementPresent on web element link_link_opportunity_name_dynamic
        # Wait for element to be visible
        self.do.wait_for_visible(self.link_link_opportunity_name_dynamic.format(opportunity_name), timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.link_link_opportunity_name_dynamic.format(opportunity_name))


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

