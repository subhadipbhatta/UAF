from collab.ui.base.base_page_playwright import BasePagePlaywright


class CaseRecordTypeSelectionPage(BasePagePlaywright):
    btn_home_health_radio = "role|radio[name='Home Health']"
    btn_admission_radio = "role|radio[name='Admission Record type for notification and approval of an inpatient admission.']"
    btn_complaint_radio = "role|radio[name='Complaint Record type for review and resolution of a complaint.']"
    btn_next_button = "role|button[name='Next']"
    btn_cancel_button = "role|button[name='Cancel']"

    def __init__(self, page):
        super(CaseRecordTypeSelectionPage, self).__init__(page)

    def click_btn_home_health_radio(self):
        # This is the function to perform click on web element btn_home_health_radio
        self.do.click(self.btn_home_health_radio)
        return self

    def click_btn_admission_radio(self):
        # This is the function to perform click on web element btn_admission_radio
        self.do.click(self.btn_admission_radio)
        return self

    def click_btn_complaint_radio(self):
        # This is the function to perform click on web element btn_complaint_radio
        self.do.click(self.btn_complaint_radio)
        return self

    def click_btn_next_button(self):
        # This is the function to perform click on web element btn_next_button
        self.do.click(self.btn_next_button)
        return self

    def get_text_btn_next_button(self):
        # This is the function to perform getText on web element btn_next_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_next_button, timeout=30000)
        return self.do.get_text(self.btn_next_button)

    def get_attribute_btn_next_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_next_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_next_button, timeout=30000)
        return self.do.get_attribute(self.btn_next_button, attribute)

    def click_btn_cancel_button(self):
        # This is the function to perform click on web element btn_cancel_button
        self.do.click(self.btn_cancel_button)
        return self

    def get_text_btn_cancel_button(self):
        # This is the function to perform getText on web element btn_cancel_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_cancel_button, timeout=30000)
        return self.do.get_text(self.btn_cancel_button)

    def get_attribute_btn_cancel_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_cancel_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_cancel_button, timeout=30000)
        return self.do.get_attribute(self.btn_cancel_button, attribute)

    def is_present_btn_home_health_radio(self):
        # This is the function to perform verifyIsElementPresent on web element btn_home_health_radio
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_home_health_radio, timeout=30000)
        return self.verify.is_present(self.btn_home_health_radio)

    def is_present_btn_admission_radio(self):
        # This is the function to perform verifyIsElementPresent on web element btn_admission_radio
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_admission_radio, timeout=30000)
        return self.verify.is_present(self.btn_admission_radio)

    def is_present_btn_complaint_radio(self):
        # This is the function to perform verifyIsElementPresent on web element btn_complaint_radio
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_complaint_radio, timeout=30000)
        return self.verify.is_present(self.btn_complaint_radio)

    def is_present_btn_next_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_next_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_next_button, timeout=30000)
        return self.verify.is_present(self.btn_next_button)

    def is_text_btn_next_button(self, text):
        # This is the function to perform verifyElementText on web element btn_next_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_next_button, timeout=30000)
        return self.verify.is_text(self.btn_next_button, text)

    def is_present_btn_cancel_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_cancel_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_cancel_button, timeout=30000)
        return self.verify.is_present(self.btn_cancel_button)

    def is_text_btn_cancel_button(self, text):
        # This is the function to perform verifyElementText on web element btn_cancel_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_cancel_button, timeout=30000)
        return self.verify.is_text(self.btn_cancel_button, text)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

