from collab.ui.base.base_page_playwright import BasePagePlaywright


class HomeDashboardPage(BasePagePlaywright):
    lb_home_heading = "role|heading[name='Home']"
    btn_home_menu_item = "role|menuitem[name='Home']"
    lb_tasks_heading = "role|heading[name='Tasks']"
    lb_recent_records_heading = "role|heading[name='Recent Records']"
    lb_todays_events_heading = "role|heading[name='Today's Events']"
    btn_new_task_button = "role|button[name='New Task']"
    btn_view_all_tasks_button = "text|View All"
    btn_view_all_recent_records_button = "role|button[name='View All Recent Records']"
    btn_refresh_this_feed_button = "role|button[name='Refresh this feed']"

    def __init__(self, page):
        super(HomeDashboardPage, self).__init__(page)

    def get_text_lb_home_heading(self):
        # This is the function to perform getText on web element lb_home_heading
        return self.do.get_text(self.lb_home_heading)

    def click_btn_home_menu_item(self):
        # This is the function to perform click on web element btn_home_menu_item
        self.do.click(self.btn_home_menu_item)
        return self

    def get_text_btn_home_menu_item(self):
        # This is the function to perform getText on web element btn_home_menu_item
        return self.do.get_text(self.btn_home_menu_item)

    def get_attribute_btn_home_menu_item(self, attribute):
        # This is the function to perform getAttribute on web element btn_home_menu_item
        return self.do.get_attribute(self.btn_home_menu_item, attribute)

    def get_text_lb_tasks_heading(self):
        # This is the function to perform getText on web element lb_tasks_heading
        return self.do.get_text(self.lb_tasks_heading)

    def get_text_lb_recent_records_heading(self):
        # This is the function to perform getText on web element lb_recent_records_heading
        return self.do.get_text(self.lb_recent_records_heading)

    def get_text_lb_todays_events_heading(self):
        # This is the function to perform getText on web element lb_todays_events_heading
        return self.do.get_text(self.lb_todays_events_heading)

    def click_btn_new_task_button(self):
        # This is the function to perform click on web element btn_new_task_button
        self.do.click(self.btn_new_task_button)
        return self

    def get_text_btn_new_task_button(self):
        # This is the function to perform getText on web element btn_new_task_button
        return self.do.get_text(self.btn_new_task_button)

    def get_attribute_btn_new_task_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_new_task_button
        return self.do.get_attribute(self.btn_new_task_button, attribute)

    def click_btn_view_all_tasks_button(self):
        # This is the function to perform click on web element btn_view_all_tasks_button
        self.do.click(self.btn_view_all_tasks_button)
        return self

    def get_text_btn_view_all_tasks_button(self):
        # This is the function to perform getText on web element btn_view_all_tasks_button
        return self.do.get_text(self.btn_view_all_tasks_button)

    def get_attribute_btn_view_all_tasks_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_view_all_tasks_button
        return self.do.get_attribute(self.btn_view_all_tasks_button, attribute)

    def click_btn_view_all_recent_records_button(self):
        # This is the function to perform click on web element btn_view_all_recent_records_button
        self.do.click(self.btn_view_all_recent_records_button)
        return self

    def get_text_btn_view_all_recent_records_button(self):
        # This is the function to perform getText on web element btn_view_all_recent_records_button
        return self.do.get_text(self.btn_view_all_recent_records_button)

    def get_attribute_btn_view_all_recent_records_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_view_all_recent_records_button
        return self.do.get_attribute(self.btn_view_all_recent_records_button, attribute)

    def click_btn_refresh_this_feed_button(self):
        # This is the function to perform click on web element btn_refresh_this_feed_button
        self.do.click(self.btn_refresh_this_feed_button)
        return self

    def get_text_btn_refresh_this_feed_button(self):
        # This is the function to perform getText on web element btn_refresh_this_feed_button
        return self.do.get_text(self.btn_refresh_this_feed_button)

    def get_attribute_btn_refresh_this_feed_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_refresh_this_feed_button
        return self.do.get_attribute(self.btn_refresh_this_feed_button, attribute)

    def is_text_lb_home_heading(self, text):
        # This is the function to perform verifyElementText on web element lb_home_heading
        return self.verify.is_text(self.lb_home_heading, text)

    def is_present_lb_home_heading(self):
        # This is the function to perform verifyIsElementPresent on web element lb_home_heading
        return self.verify.is_present(self.lb_home_heading)

    def is_present_btn_home_menu_item(self):
        # This is the function to perform verifyIsElementPresent on web element btn_home_menu_item
        return self.verify.is_present(self.btn_home_menu_item)

    def is_text_btn_home_menu_item(self, text):
        # This is the function to perform verifyElementText on web element btn_home_menu_item
        return self.verify.is_text(self.btn_home_menu_item, text)

    def is_text_lb_tasks_heading(self, text):
        # This is the function to perform verifyElementText on web element lb_tasks_heading
        return self.verify.is_text(self.lb_tasks_heading, text)

    def is_present_lb_tasks_heading(self):
        # This is the function to perform verifyIsElementPresent on web element lb_tasks_heading
        return self.verify.is_present(self.lb_tasks_heading)

    def is_text_lb_recent_records_heading(self, text):
        # This is the function to perform verifyElementText on web element lb_recent_records_heading
        return self.verify.is_text(self.lb_recent_records_heading, text)

    def is_present_lb_recent_records_heading(self):
        # This is the function to perform verifyIsElementPresent on web element lb_recent_records_heading
        return self.verify.is_present(self.lb_recent_records_heading)

    def is_text_lb_todays_events_heading(self, text):
        # This is the function to perform verifyElementText on web element lb_todays_events_heading
        return self.verify.is_text(self.lb_todays_events_heading, text)

    def is_present_lb_todays_events_heading(self):
        # This is the function to perform verifyIsElementPresent on web element lb_todays_events_heading
        return self.verify.is_present(self.lb_todays_events_heading)

    def is_present_btn_new_task_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_new_task_button
        return self.verify.is_present(self.btn_new_task_button)

    def is_text_btn_new_task_button(self, text):
        # This is the function to perform verifyElementText on web element btn_new_task_button
        return self.verify.is_text(self.btn_new_task_button, text)

    def is_present_btn_view_all_tasks_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_view_all_tasks_button
        return self.verify.is_present(self.btn_view_all_tasks_button)

    def is_text_btn_view_all_tasks_button(self, text):
        # This is the function to perform verifyElementText on web element btn_view_all_tasks_button
        return self.verify.is_text(self.btn_view_all_tasks_button, text)

    def is_present_btn_view_all_recent_records_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_view_all_recent_records_button
        return self.verify.is_present(self.btn_view_all_recent_records_button)

    def is_text_btn_view_all_recent_records_button(self, text):
        # This is the function to perform verifyElementText on web element btn_view_all_recent_records_button
        return self.verify.is_text(self.btn_view_all_recent_records_button, text)

    def is_present_btn_refresh_this_feed_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_refresh_this_feed_button
        return self.verify.is_present(self.btn_refresh_this_feed_button)

    def is_text_btn_refresh_this_feed_button(self, text):
        # This is the function to perform verifyElementText on web element btn_refresh_this_feed_button
        return self.verify.is_text(self.btn_refresh_this_feed_button, text)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

