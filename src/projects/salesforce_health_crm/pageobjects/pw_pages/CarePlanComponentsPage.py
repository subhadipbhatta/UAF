from collab.ui.base.base_page_playwright import BasePagePlaywright


class CarePlanComponentsPage(BasePagePlaywright):
    lb_select_care_plan_components_heading = "role|heading[name='Select Care Plan Components']"
    tb_care_plan_name_field = "role|textbox[name='Care Plan Name']"
    tb_start_date_field = "role|textbox[name='Start Date']"
    tb_end_date_field = "role|textbox[name='End Date']"
    btn_start_date_picker_button = "role|button[name='Select Date']"
    cmb_related_case_combobox = "role|combobox[name='Related Case']"
    cmb_related_clinical_service_request_combobox = "role|combobox[name='Related Clinical Service Request']"
    btn_previous_button = "role|button[name='Previous']"
    btn_save_button = "role|button[name='Save']"
    lb_care_plan_heading = "role|heading[name='Care Plan']"

    def __init__(self, page):
        super(CarePlanComponentsPage, self).__init__(page)

    def get_text_lb_select_care_plan_components_heading(self):
        # This is the function to perform getText on web element lb_select_care_plan_components_heading
        return self.do.get_text(self.lb_select_care_plan_components_heading)

    def input_text_tb_care_plan_name_field(self, text):
        # This is the function to perform setText on web element tb_care_plan_name_field
        self.do.input_text(self.tb_care_plan_name_field, text)
        return self

    def get_value_tb_care_plan_name_field(self):
        # This is the function to perform getValue on web element tb_care_plan_name_field
        return self.do.get_value(self.tb_care_plan_name_field)

    def clear_value_tb_care_plan_name_field(self):
        # This is the function to perform clearText on web element tb_care_plan_name_field
        self.do.clear_value(self.tb_care_plan_name_field)
        return self

    def get_attribute_tb_care_plan_name_field(self, attribute):
        # This is the function to perform getAttribute on web element tb_care_plan_name_field
        return self.do.get_attribute(self.tb_care_plan_name_field, attribute)

    def input_text_tb_start_date_field(self, text):
        # This is the function to perform setText on web element tb_start_date_field
        self.do.input_text(self.tb_start_date_field, text)
        return self

    def get_value_tb_start_date_field(self):
        # This is the function to perform getValue on web element tb_start_date_field
        return self.do.get_value(self.tb_start_date_field)

    def clear_value_tb_start_date_field(self):
        # This is the function to perform clearText on web element tb_start_date_field
        self.do.clear_value(self.tb_start_date_field)
        return self

    def get_attribute_tb_start_date_field(self, attribute):
        # This is the function to perform getAttribute on web element tb_start_date_field
        return self.do.get_attribute(self.tb_start_date_field, attribute)

    def input_text_tb_end_date_field(self, text):
        # This is the function to perform setText on web element tb_end_date_field
        self.do.input_text(self.tb_end_date_field, text)
        return self

    def get_value_tb_end_date_field(self):
        # This is the function to perform getValue on web element tb_end_date_field
        return self.do.get_value(self.tb_end_date_field)

    def clear_value_tb_end_date_field(self):
        # This is the function to perform clearText on web element tb_end_date_field
        self.do.clear_value(self.tb_end_date_field)
        return self

    def get_attribute_tb_end_date_field(self, attribute):
        # This is the function to perform getAttribute on web element tb_end_date_field
        return self.do.get_attribute(self.tb_end_date_field, attribute)

    def click_btn_start_date_picker_button(self):
        # This is the function to perform click on web element btn_start_date_picker_button
        self.do.click(self.btn_start_date_picker_button)
        return self

    def get_text_btn_start_date_picker_button(self):
        # This is the function to perform getText on web element btn_start_date_picker_button
        return self.do.get_text(self.btn_start_date_picker_button)

    def get_attribute_btn_start_date_picker_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_start_date_picker_button
        return self.do.get_attribute(self.btn_start_date_picker_button, attribute)

    def drop_down_select_item_by_value_cmb_related_case_combobox(self, value):
        # This is the function to perform selectByValue on web element cmb_related_case_combobox
        self.do.drop_down_select_item_by_value(self.cmb_related_case_combobox, value)
        return self

    def drop_down_select_item_by_text_cmb_related_case_combobox(self, text):
        # This is the function to perform selectByText on web element cmb_related_case_combobox
        self.do.drop_down_select_item_by_text(self.cmb_related_case_combobox, text)
        return self

    def combo_box_get_all_selected_values_cmb_related_case_combobox(self):
        # This is the function to perform getAllSelectedValues on web element cmb_related_case_combobox
        return self.do.combo_box_get_all_selected_values(self.cmb_related_case_combobox)

    def drop_down_select_item_by_value_cmb_related_clinical_service_request_combobox(self, value):
        # This is the function to perform selectByValue on web element cmb_related_clinical_service_request_combobox
        self.do.drop_down_select_item_by_value(self.cmb_related_clinical_service_request_combobox, value)
        return self

    def drop_down_select_item_by_text_cmb_related_clinical_service_request_combobox(self, text):
        # This is the function to perform selectByText on web element cmb_related_clinical_service_request_combobox
        self.do.drop_down_select_item_by_text(self.cmb_related_clinical_service_request_combobox, text)
        return self

    def combo_box_get_all_selected_values_cmb_related_clinical_service_request_combobox(self):
        # This is the function to perform getAllSelectedValues on web element cmb_related_clinical_service_request_combobox
        return self.do.combo_box_get_all_selected_values(self.cmb_related_clinical_service_request_combobox)

    def click_btn_previous_button(self):
        # This is the function to perform click on web element btn_previous_button
        self.do.click(self.btn_previous_button)
        return self

    def get_text_btn_previous_button(self):
        # This is the function to perform getText on web element btn_previous_button
        return self.do.get_text(self.btn_previous_button)

    def get_attribute_btn_previous_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_previous_button
        return self.do.get_attribute(self.btn_previous_button, attribute)

    def click_btn_save_button(self):
        # This is the function to perform click on web element btn_save_button
        self.do.click(self.btn_save_button)
        return self

    def get_text_btn_save_button(self):
        # This is the function to perform getText on web element btn_save_button
        return self.do.get_text(self.btn_save_button)

    def get_attribute_btn_save_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_save_button
        return self.do.get_attribute(self.btn_save_button, attribute)

    def get_text_lb_care_plan_heading(self):
        # This is the function to perform getText on web element lb_care_plan_heading
        return self.do.get_text(self.lb_care_plan_heading)

    def is_text_lb_select_care_plan_components_heading(self, text):
        # This is the function to perform verifyElementText on web element lb_select_care_plan_components_heading
        return self.verify.is_text(self.lb_select_care_plan_components_heading, text)

    def is_present_lb_select_care_plan_components_heading(self):
        # This is the function to perform verifyIsElementPresent on web element lb_select_care_plan_components_heading
        return self.verify.is_present(self.lb_select_care_plan_components_heading)

    def is_present_tb_care_plan_name_field(self):
        # This is the function to perform verifyIsElementPresent on web element tb_care_plan_name_field
        return self.verify.is_present(self.tb_care_plan_name_field)

    def is_value_tb_care_plan_name_field(self, value):
        # This is the function to perform verifyElementValue on web element tb_care_plan_name_field
        return self.verify.is_value(self.tb_care_plan_name_field, value)

    def is_present_tb_start_date_field(self):
        # This is the function to perform verifyIsElementPresent on web element tb_start_date_field
        return self.verify.is_present(self.tb_start_date_field)

    def is_value_tb_start_date_field(self, value):
        # This is the function to perform verifyElementValue on web element tb_start_date_field
        return self.verify.is_value(self.tb_start_date_field, value)

    def is_present_tb_end_date_field(self):
        # This is the function to perform verifyIsElementPresent on web element tb_end_date_field
        return self.verify.is_present(self.tb_end_date_field)

    def is_value_tb_end_date_field(self, value):
        # This is the function to perform verifyElementValue on web element tb_end_date_field
        return self.verify.is_value(self.tb_end_date_field, value)

    def is_present_btn_start_date_picker_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_start_date_picker_button
        return self.verify.is_present(self.btn_start_date_picker_button)

    def is_text_btn_start_date_picker_button(self, text):
        # This is the function to perform verifyElementText on web element btn_start_date_picker_button
        return self.verify.is_text(self.btn_start_date_picker_button, text)

    def is_present_cmb_related_case_combobox(self):
        # This is the function to perform verifyIsElementPresent on web element cmb_related_case_combobox
        return self.verify.is_present(self.cmb_related_case_combobox)

    def is_present_cmb_related_clinical_service_request_combobox(self):
        # This is the function to perform verifyIsElementPresent on web element cmb_related_clinical_service_request_combobox
        return self.verify.is_present(self.cmb_related_clinical_service_request_combobox)

    def is_present_btn_previous_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_previous_button
        return self.verify.is_present(self.btn_previous_button)

    def is_text_btn_previous_button(self, text):
        # This is the function to perform verifyElementText on web element btn_previous_button
        return self.verify.is_text(self.btn_previous_button, text)

    def is_present_btn_save_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_save_button
        return self.verify.is_present(self.btn_save_button)

    def is_text_btn_save_button(self, text):
        # This is the function to perform verifyElementText on web element btn_save_button
        return self.verify.is_text(self.btn_save_button, text)

    def is_text_lb_care_plan_heading(self, text):
        # This is the function to perform verifyElementText on web element lb_care_plan_heading
        return self.verify.is_text(self.lb_care_plan_heading, text)

    def is_present_lb_care_plan_heading(self):
        # This is the function to perform verifyIsElementPresent on web element lb_care_plan_heading
        return self.verify.is_present(self.lb_care_plan_heading)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

