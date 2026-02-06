from collab.ui.base.base_page_playwright import BasePagePlaywright


class OpportunitiesListPage(BasePagePlaywright):
    btn_btn_new = "xpath|//button[normalize-space()='New' and contains(@class, 'slds-button')]"

    def __init__(self, page):
        super(OpportunitiesListPage, self).__init__(page)

    def click_btn_btn_new(self):
        # This is the function to perform click on web element btn_btn_new
        self.do.click_first(self.btn_btn_new)
        return self


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

