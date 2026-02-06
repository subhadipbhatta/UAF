from collab.ui.base.base_page_playwright import BasePagePlaywright


class OpportunityDetailPage(BasePagePlaywright):
    btn_btn_show_more_actions = "xpath|//button[.//span[contains(@class, 'slds-assistive-text') and contains(normalize-space(.), 'Show more actions')]]"
    mnu_mnu_delete = "xpath|//a[.//span[normalize-space()='Delete'] and @role='menuitem']"
    btn_btn_delete_confirm = "xpath|//button[@title='Delete' and contains(@class, 'slds-button')]"
    lb_lb_opportunity_name = "xpath|//span[contains(@class, 'uiOutputText') and ancestor::*[contains(@class, 'forcePageBlockSectionRow')]]"

    def __init__(self, page):
        super(OpportunityDetailPage, self).__init__(page)

    def click_btn_btn_show_more_actions(self):
        # This is the function to perform click on web element btn_btn_show_more_actions
        self.do.click_first(self.btn_btn_show_more_actions)
        return self

    def click_mnu_mnu_delete(self):
        # This is the function to perform click on web element mnu_mnu_delete
        self.do.click_first(self.mnu_mnu_delete)
        return self

    def click_btn_btn_delete_confirm(self):
        # This is the function to perform click on web element btn_btn_delete_confirm
        self.do.click_first(self.btn_btn_delete_confirm)
        return self

    def get_text_lb_lb_opportunity_name(self):
        # This is the function to perform getText on web element lb_lb_opportunity_name
        return self.do.get_text_first(self.lb_lb_opportunity_name)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

