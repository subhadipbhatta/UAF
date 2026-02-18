from collab.ui.base.base_page_playwright import BasePagePlaywright


class OpportunitiesListPage(BasePagePlaywright):
    btn_btn_new = "xpath|//button[.//span[text()='New'] or @name='New']"
    tb_tb_search_list = "xpath|//input[contains(@placeholder, 'Search this list')]"
    link_link_opportunity_dynamic = "xpath|//a[@data-refid='recordId' and contains(@href, '/Opportunity/')]//span[contains(text(), '{}')]"
    grd_grd_opportunities = "xpath|//table[contains(@class, 'slds-table')]"
    lb_lb_item_count = "xpath|//span[@class='countSortedByFilteredBy']//span"
    btn_btn_refresh = "xpath|//button[contains(@title, 'Refresh') or .//span[text()='Refresh']]"

    def __init__(self, page):
        super(OpportunitiesListPage, self).__init__(page)

    def click_btn_btn_new(self):
        # This is the function to perform click on web element btn_btn_new
        self.do.click_first(self.btn_btn_new)
        return self

    def input_text_tb_tb_search_list(self, text):
        # This is the function to perform setText on web element tb_tb_search_list
        # Using first locator chaining
        self.do.input_text(self.tb_tb_search_list, text)
        return self

    def clear_value_tb_tb_search_list(self):
        # This is the function to perform clearText on web element tb_tb_search_list
        # Using first locator chaining
        self.do.clear_value(self.tb_tb_search_list)
        return self

    def click_link_link_opportunity_dynamic(self, opportunity_name):
        # This is the function to perform click on web element link_link_opportunity_dynamic
        self.do.click_first(self.link_link_opportunity_dynamic.format(opportunity_name))
        return self

    def get_text_link_link_opportunity_dynamic(self, opportunity_name):
        # This is the function to perform getText on web element link_link_opportunity_dynamic
        return self.do.get_text_first(self.link_link_opportunity_dynamic.format(opportunity_name))

    def get_row_count_grd_grd_opportunities(self):
        # This is the function to perform getRowCount on web element grd_grd_opportunities
        # Using first locator chaining
        return self.do.get_row_count(self.grd_grd_opportunities)

    def get_text_lb_lb_item_count(self):
        # This is the function to perform getText on web element lb_lb_item_count
        return self.do.get_text_first(self.lb_lb_item_count)

    def click_btn_btn_refresh(self):
        # This is the function to perform click on web element btn_btn_refresh
        self.do.click_first(self.btn_btn_refresh)
        return self

    def is_present_btn_btn_new(self):
        # This is the function to perform verifyIsElementPresent on web element btn_btn_new
        # Using first locator chaining
        return self.verify.is_present(self.btn_btn_new)

    def is_present_link_link_opportunity_dynamic(self, opportunity_name):
        # This is the function to perform verifyIsElementPresent on web element link_link_opportunity_dynamic
        # Using first locator chaining
        return self.verify.is_present(self.link_link_opportunity_dynamic.format(opportunity_name))

    def is_present_grd_grd_opportunities(self):
        # This is the function to perform verifyIsElementPresent on web element grd_grd_opportunities
        # Using first locator chaining
        return self.verify.is_present(self.grd_grd_opportunities)

    def is_present_lb_lb_item_count(self):
        # This is the function to perform verifyIsElementPresent on web element lb_lb_item_count
        # Using first locator chaining
        return self.verify.is_present(self.lb_lb_item_count)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

