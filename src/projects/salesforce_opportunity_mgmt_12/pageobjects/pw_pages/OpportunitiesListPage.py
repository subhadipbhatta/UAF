from collab.ui.base.base_page_playwright import BasePagePlaywright


class OpportunitiesListPage(BasePagePlaywright):
    div_div_new = "xpath|//div[@title='New']"
    link_link_opportunity_dynamic = "xpath|//a[@data-refid='recordId' and @title='{}']"

    def __init__(self, page):
        super(OpportunitiesListPage, self).__init__(page)

    def click_div_div_new(self):
        # This is the function to perform click on web element div_div_new
        self.do.click_first(self.div_div_new)
        return self

    def click_link_link_opportunity_dynamic(self, opportunity_name):
        # This is the function to perform click on web element link_link_opportunity_dynamic
        self.do.click_first(self.link_link_opportunity_dynamic.format(opportunity_name))
        return self

    def get_text_link_link_opportunity_dynamic(self, opportunity_name):
        # This is the function to perform getText on web element link_link_opportunity_dynamic
        return self.do.get_text_first(self.link_link_opportunity_dynamic.format(opportunity_name))


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

