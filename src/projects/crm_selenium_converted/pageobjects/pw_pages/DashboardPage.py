from collab.ui.base.base_page_playwright import BasePagePlaywright


class DashboardPage(BasePagePlaywright):
    mnu_mnu_dashboard = "xpath|//span[normalize-space()='Dashboard']"
    mnu_mnu_clients = "xpath|//span[normalize-space()='Clients']"
    mnu_mnu_projects = "xpath|//span[normalize-space()='Projects']"
    mnu_mnu_tasks = "xpath|//span[normalize-space()='Tasks']"

    def __init__(self, page):
        super(DashboardPage, self).__init__(page)

    def click_mnu_mnu_dashboard(self):
        # This is the function to perform click on web element mnu_mnu_dashboard
        self.do.click_first(self.mnu_mnu_dashboard)
        return self

    def get_text_mnu_mnu_dashboard(self):
        # This is the function to perform getText on web element mnu_mnu_dashboard
        return self.do.get_text_first(self.mnu_mnu_dashboard)

    def click_mnu_mnu_clients(self):
        # This is the function to perform click on web element mnu_mnu_clients
        self.do.click_first(self.mnu_mnu_clients)
        return self

    def get_text_mnu_mnu_clients(self):
        # This is the function to perform getText on web element mnu_mnu_clients
        return self.do.get_text_first(self.mnu_mnu_clients)

    def click_mnu_mnu_projects(self):
        # This is the function to perform click on web element mnu_mnu_projects
        self.do.click_first(self.mnu_mnu_projects)
        return self

    def get_text_mnu_mnu_projects(self):
        # This is the function to perform getText on web element mnu_mnu_projects
        return self.do.get_text_first(self.mnu_mnu_projects)

    def click_mnu_mnu_tasks(self):
        # This is the function to perform click on web element mnu_mnu_tasks
        self.do.click_first(self.mnu_mnu_tasks)
        return self

    def get_text_mnu_mnu_tasks(self):
        # This is the function to perform getText on web element mnu_mnu_tasks
        return self.do.get_text_first(self.mnu_mnu_tasks)

    def is_present_mnu_mnu_dashboard(self):
        # This is the function to perform verifyIsElementPresent on web element mnu_mnu_dashboard
        # Using first locator chaining
        return self.verify.is_present(self.mnu_mnu_dashboard)

    def is_present_mnu_mnu_clients(self):
        # This is the function to perform verifyIsElementPresent on web element mnu_mnu_clients
        # Using first locator chaining
        return self.verify.is_present(self.mnu_mnu_clients)

    def is_present_mnu_mnu_projects(self):
        # This is the function to perform verifyIsElementPresent on web element mnu_mnu_projects
        # Using first locator chaining
        return self.verify.is_present(self.mnu_mnu_projects)

    def is_present_mnu_mnu_tasks(self):
        # This is the function to perform verifyIsElementPresent on web element mnu_mnu_tasks
        # Using first locator chaining
        return self.verify.is_present(self.mnu_mnu_tasks)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

