from collab.ui.base.base_page_playwright import BasePagePlaywright


class CarePlanCreationDialogPage(BasePagePlaywright):
    lb_create_care_plan_heading = "role|heading[name='Create a Care Plan']"
    btn_close_button = "role|button[name='Close']"
    btn_next_button = "role|button[name='Next']"
    lb_assessments_label = "text|Assessments"
    lb_care_plan_templates_label = "text|Care Plan Templates"
    lb_care_gaps_label = "text|Care Gaps"

    def __init__(self, page):
        super(CarePlanCreationDialogPage, self).__init__(page)

    def get_text_lb_create_care_plan_heading(self):
        # This is the function to perform getText on web element lb_create_care_plan_heading
        return self.do.get_text(self.lb_create_care_plan_heading)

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

    def get_text_lb_assessments_label(self):
        # This is the function to perform getText on web element lb_assessments_label
        return self.do.get_text(self.lb_assessments_label)

    def get_text_lb_care_plan_templates_label(self):
        # This is the function to perform getText on web element lb_care_plan_templates_label
        return self.do.get_text(self.lb_care_plan_templates_label)

    def get_text_lb_care_gaps_label(self):
        # This is the function to perform getText on web element lb_care_gaps_label
        return self.do.get_text(self.lb_care_gaps_label)

    def is_text_lb_create_care_plan_heading(self, text):
        # This is the function to perform verifyElementText on web element lb_create_care_plan_heading
        return self.verify.is_text(self.lb_create_care_plan_heading, text)

    def is_present_lb_create_care_plan_heading(self):
        # This is the function to perform verifyIsElementPresent on web element lb_create_care_plan_heading
        return self.verify.is_present(self.lb_create_care_plan_heading)

    def is_present_btn_close_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_close_button
        return self.verify.is_present(self.btn_close_button)

    def is_text_btn_close_button(self, text):
        # This is the function to perform verifyElementText on web element btn_close_button
        return self.verify.is_text(self.btn_close_button, text)

    def is_present_btn_next_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_next_button
        return self.verify.is_present(self.btn_next_button)

    def is_text_btn_next_button(self, text):
        # This is the function to perform verifyElementText on web element btn_next_button
        return self.verify.is_text(self.btn_next_button, text)

    def is_text_lb_assessments_label(self, text):
        # This is the function to perform verifyElementText on web element lb_assessments_label
        return self.verify.is_text(self.lb_assessments_label, text)

    def is_present_lb_assessments_label(self):
        # This is the function to perform verifyIsElementPresent on web element lb_assessments_label
        return self.verify.is_present(self.lb_assessments_label)

    def is_text_lb_care_plan_templates_label(self, text):
        # This is the function to perform verifyElementText on web element lb_care_plan_templates_label
        return self.verify.is_text(self.lb_care_plan_templates_label, text)

    def is_present_lb_care_plan_templates_label(self):
        # This is the function to perform verifyIsElementPresent on web element lb_care_plan_templates_label
        return self.verify.is_present(self.lb_care_plan_templates_label)

    def is_text_lb_care_gaps_label(self, text):
        # This is the function to perform verifyElementText on web element lb_care_gaps_label
        return self.verify.is_text(self.lb_care_gaps_label, text)

    def is_present_lb_care_gaps_label(self):
        # This is the function to perform verifyIsElementPresent on web element lb_care_gaps_label
        return self.verify.is_present(self.lb_care_gaps_label)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

