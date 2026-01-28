from collab.ui.base.base_page_playwright import BasePagePlaywright


class CarePlanTemplateSelectionPage(BasePagePlaywright):
    lb_select_care_plan_templates_heading = "role|heading[name='Select care plan templates']"
    tb_templates_search_field = "role|textbox[name='Templates']"
    btn_search_button = "role|button[name='Search']"
    btn_next_button = "role|button[name='Next']"
    btn_close_button = "role|button[name='Close']"
    link_previous_page_link = "role|link[name='Previous Page']"
    link_next_page_link = "role|link[name='Next Page']"

    def __init__(self, page):
        super(CarePlanTemplateSelectionPage, self).__init__(page)

    def get_text_lb_select_care_plan_templates_heading(self):
        # This is the function to perform getText on web element lb_select_care_plan_templates_heading
        return self.do.get_text(self.lb_select_care_plan_templates_heading)

    def input_text_tb_templates_search_field(self, text):
        # This is the function to perform setText on web element tb_templates_search_field
        self.do.input_text(self.tb_templates_search_field, text)
        return self

    def get_value_tb_templates_search_field(self):
        # This is the function to perform getValue on web element tb_templates_search_field
        return self.do.get_value(self.tb_templates_search_field)

    def clear_value_tb_templates_search_field(self):
        # This is the function to perform clearText on web element tb_templates_search_field
        self.do.clear_value(self.tb_templates_search_field)
        return self

    def get_attribute_tb_templates_search_field(self, attribute):
        # This is the function to perform getAttribute on web element tb_templates_search_field
        return self.do.get_attribute(self.tb_templates_search_field, attribute)

    def click_btn_search_button(self):
        # This is the function to perform click on web element btn_search_button
        self.do.click(self.btn_search_button)
        return self

    def get_text_btn_search_button(self):
        # This is the function to perform getText on web element btn_search_button
        return self.do.get_text(self.btn_search_button)

    def get_attribute_btn_search_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_search_button
        return self.do.get_attribute(self.btn_search_button, attribute)

    def click_btn_next_button(self):
        # This is the function to perform click on web element btn_next_button
        self.do.click(self.btn_next_button)
        return self

    def get_text_btn_next_button(self):
        # This is the function to perform getText on web element btn_next_button
        return self.do.get_text(self.btn_next_button)

    def get_attribute_btn_next_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_next_button
        return self.do.get_attribute(self.btn_next_button, attribute)

    def click_btn_close_button(self):
        # This is the function to perform click on web element btn_close_button
        self.do.click(self.btn_close_button)
        return self

    def get_text_btn_close_button(self):
        # This is the function to perform getText on web element btn_close_button
        return self.do.get_text(self.btn_close_button)

    def get_attribute_btn_close_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_close_button
        return self.do.get_attribute(self.btn_close_button, attribute)

    def click_link_previous_page_link(self):
        # This is the function to perform click on web element link_previous_page_link
        self.do.click(self.link_previous_page_link)
        return self

    def get_text_link_previous_page_link(self):
        # This is the function to perform getText on web element link_previous_page_link
        return self.do.get_text(self.link_previous_page_link)

    def click_link_next_page_link(self):
        # This is the function to perform click on web element link_next_page_link
        self.do.click(self.link_next_page_link)
        return self

    def get_text_link_next_page_link(self):
        # This is the function to perform getText on web element link_next_page_link
        return self.do.get_text(self.link_next_page_link)

    def is_text_lb_select_care_plan_templates_heading(self, text):
        # This is the function to perform verifyElementText on web element lb_select_care_plan_templates_heading
        return self.verify.is_text(self.lb_select_care_plan_templates_heading, text)

    def is_present_lb_select_care_plan_templates_heading(self):
        # This is the function to perform verifyIsElementPresent on web element lb_select_care_plan_templates_heading
        return self.verify.is_present(self.lb_select_care_plan_templates_heading)

    def is_present_tb_templates_search_field(self):
        # This is the function to perform verifyIsElementPresent on web element tb_templates_search_field
        return self.verify.is_present(self.tb_templates_search_field)

    def is_value_tb_templates_search_field(self, value):
        # This is the function to perform verifyElementValue on web element tb_templates_search_field
        return self.verify.is_value(self.tb_templates_search_field, value)

    def is_present_btn_search_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_search_button
        return self.verify.is_present(self.btn_search_button)

    def is_text_btn_search_button(self, text):
        # This is the function to perform verifyElementText on web element btn_search_button
        return self.verify.is_text(self.btn_search_button, text)

    def is_present_btn_next_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_next_button
        return self.verify.is_present(self.btn_next_button)

    def is_text_btn_next_button(self, text):
        # This is the function to perform verifyElementText on web element btn_next_button
        return self.verify.is_text(self.btn_next_button, text)

    def is_present_btn_close_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_close_button
        return self.verify.is_present(self.btn_close_button)

    def is_text_btn_close_button(self, text):
        # This is the function to perform verifyElementText on web element btn_close_button
        return self.verify.is_text(self.btn_close_button, text)

    def is_text_link_previous_page_link(self, text):
        # This is the function to perform verifyElementText on web element link_previous_page_link
        return self.verify.is_text(self.link_previous_page_link, text)

    def is_present_link_previous_page_link(self):
        # This is the function to perform verifyIsElementPresent on web element link_previous_page_link
        return self.verify.is_present(self.link_previous_page_link)

    def is_text_link_next_page_link(self, text):
        # This is the function to perform verifyElementText on web element link_next_page_link
        return self.verify.is_text(self.link_next_page_link, text)

    def is_present_link_next_page_link(self):
        # This is the function to perform verifyIsElementPresent on web element link_next_page_link
        return self.verify.is_present(self.link_next_page_link)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

