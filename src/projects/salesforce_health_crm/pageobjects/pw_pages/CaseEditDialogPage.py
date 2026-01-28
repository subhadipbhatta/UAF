from collab.ui.base.base_page_playwright import BasePagePlaywright


class CaseEditDialogPage(BasePagePlaywright):
    div_edit_modal = "css_selector|div.slds-modal.slds-fade-in-open"
    cmb_account_name_field = "role|combobox[name='Account Name']"
    cmb_contact_name_field = "role|combobox[name='Contact Name']"
    cmb_status_dropdown = "role|combobox[name='Status']"
    cmb_case_origin_dropdown = "role|combobox[name='Case Origin']"
    cmb_priority_dropdown = "role|combobox[name='Priority']"
    cmb_type_dropdown = "role|combobox[name='Type']"
    cmb_case_reason_dropdown = "role|combobox[name='Case Reason']"
    tb_subject_field = "role|textbox[name='Subject']"
    tb_description_field = "role|textbox[name='Description']"
    tb_internal_comments_field = "role|textbox[name='Internal Comments']"
    btn_save_button = "role|button[name='Save']"
    btn_cancel_button = "role|button[name='Cancel']"

    def __init__(self, page):
        super(CaseEditDialogPage, self).__init__(page)

    def get_text_div_edit_modal(self):
        # This is the function to perform getText on web element div_edit_modal
        # Wait for element to be visible
        self.do.wait_for_visible(self.div_edit_modal, timeout=10000)
        return self.do.get_text(self.div_edit_modal)

    def drop_down_select_item_by_text_cmb_account_name_field(self, text):
        # This is the function to perform selectByText on web element cmb_account_name_field
        self.do.drop_down_select_item_by_text(self.cmb_account_name_field, text)
        return self

    def combo_box_get_all_selected_texts_cmb_account_name_field(self):
        # This is the function to perform getAllSelectedTexts on web element cmb_account_name_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_account_name_field, timeout=30000)
        return self.do.combo_box_get_all_selected_texts(self.cmb_account_name_field)

    def drop_down_select_item_by_text_cmb_contact_name_field(self, text):
        # This is the function to perform selectByText on web element cmb_contact_name_field
        self.do.drop_down_select_item_by_text(self.cmb_contact_name_field, text)
        return self

    def combo_box_get_all_selected_texts_cmb_contact_name_field(self):
        # This is the function to perform getAllSelectedTexts on web element cmb_contact_name_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_contact_name_field, timeout=30000)
        return self.do.combo_box_get_all_selected_texts(self.cmb_contact_name_field)

    def drop_down_select_item_by_text_cmb_status_dropdown(self, text):
        # This is the function to perform selectByText on web element cmb_status_dropdown
        self.do.drop_down_select_item_by_text(self.cmb_status_dropdown, text)
        return self

    def combo_box_get_all_selected_texts_cmb_status_dropdown(self):
        # This is the function to perform getAllSelectedTexts on web element cmb_status_dropdown
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_status_dropdown, timeout=30000)
        return self.do.combo_box_get_all_selected_texts(self.cmb_status_dropdown)

    def drop_down_select_item_by_text_cmb_case_origin_dropdown(self, text):
        # This is the function to perform selectByText on web element cmb_case_origin_dropdown
        self.do.drop_down_select_item_by_text(self.cmb_case_origin_dropdown, text)
        return self

    def combo_box_get_all_selected_texts_cmb_case_origin_dropdown(self):
        # This is the function to perform getAllSelectedTexts on web element cmb_case_origin_dropdown
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_case_origin_dropdown, timeout=30000)
        return self.do.combo_box_get_all_selected_texts(self.cmb_case_origin_dropdown)

    def drop_down_select_item_by_text_cmb_priority_dropdown(self, text):
        # This is the function to perform selectByText on web element cmb_priority_dropdown
        self.do.drop_down_select_item_by_text(self.cmb_priority_dropdown, text)
        return self

    def combo_box_get_all_selected_texts_cmb_priority_dropdown(self):
        # This is the function to perform getAllSelectedTexts on web element cmb_priority_dropdown
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_priority_dropdown, timeout=30000)
        return self.do.combo_box_get_all_selected_texts(self.cmb_priority_dropdown)

    def drop_down_select_item_by_text_cmb_type_dropdown(self, text):
        # This is the function to perform selectByText on web element cmb_type_dropdown
        self.do.drop_down_select_item_by_text(self.cmb_type_dropdown, text)
        return self

    def combo_box_get_all_selected_texts_cmb_type_dropdown(self):
        # This is the function to perform getAllSelectedTexts on web element cmb_type_dropdown
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_type_dropdown, timeout=30000)
        return self.do.combo_box_get_all_selected_texts(self.cmb_type_dropdown)

    def drop_down_select_item_by_text_cmb_case_reason_dropdown(self, text):
        # This is the function to perform selectByText on web element cmb_case_reason_dropdown
        self.do.drop_down_select_item_by_text(self.cmb_case_reason_dropdown, text)
        return self

    def combo_box_get_all_selected_texts_cmb_case_reason_dropdown(self):
        # This is the function to perform getAllSelectedTexts on web element cmb_case_reason_dropdown
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_case_reason_dropdown, timeout=30000)
        return self.do.combo_box_get_all_selected_texts(self.cmb_case_reason_dropdown)

    def input_text_tb_subject_field(self, text):
        # This is the function to perform setText on web element tb_subject_field
        self.do.input_text(self.tb_subject_field, text)
        return self

    def get_value_tb_subject_field(self):
        # This is the function to perform getValue on web element tb_subject_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_subject_field, timeout=30000)
        return self.do.get_value(self.tb_subject_field)

    def clear_value_tb_subject_field(self):
        # This is the function to perform clearText on web element tb_subject_field
        self.do.clear_value(self.tb_subject_field)
        return self

    def get_attribute_tb_subject_field(self, attribute):
        # This is the function to perform getAttribute on web element tb_subject_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_subject_field, timeout=30000)
        return self.do.get_attribute(self.tb_subject_field, attribute)

    def input_text_tb_description_field(self, text):
        # This is the function to perform setText on web element tb_description_field
        self.do.input_text(self.tb_description_field, text)
        return self

    def get_value_tb_description_field(self):
        # This is the function to perform getValue on web element tb_description_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_description_field, timeout=30000)
        return self.do.get_value(self.tb_description_field)

    def clear_value_tb_description_field(self):
        # This is the function to perform clearText on web element tb_description_field
        self.do.clear_value(self.tb_description_field)
        return self

    def get_attribute_tb_description_field(self, attribute):
        # This is the function to perform getAttribute on web element tb_description_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_description_field, timeout=30000)
        return self.do.get_attribute(self.tb_description_field, attribute)

    def input_text_tb_internal_comments_field(self, text):
        # This is the function to perform setText on web element tb_internal_comments_field
        self.do.input_text(self.tb_internal_comments_field, text)
        return self

    def get_value_tb_internal_comments_field(self):
        # This is the function to perform getValue on web element tb_internal_comments_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_internal_comments_field, timeout=30000)
        return self.do.get_value(self.tb_internal_comments_field)

    def clear_value_tb_internal_comments_field(self):
        # This is the function to perform clearText on web element tb_internal_comments_field
        self.do.clear_value(self.tb_internal_comments_field)
        return self

    def get_attribute_tb_internal_comments_field(self, attribute):
        # This is the function to perform getAttribute on web element tb_internal_comments_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_internal_comments_field, timeout=30000)
        return self.do.get_attribute(self.tb_internal_comments_field, attribute)

    def click_btn_save_button(self):
        # This is the function to perform click on web element btn_save_button
        self.do.click(self.btn_save_button)
        return self

    def get_text_btn_save_button(self):
        # This is the function to perform getText on web element btn_save_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_save_button, timeout=30000)
        return self.do.get_text(self.btn_save_button)

    def get_attribute_btn_save_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_save_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_save_button, timeout=30000)
        return self.do.get_attribute(self.btn_save_button, attribute)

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

    def is_present_div_edit_modal(self):
        # This is the function to perform verifyIsElementPresent on web element div_edit_modal
        # Wait for element to be visible
        self.do.wait_for_visible(self.div_edit_modal, timeout=10000)
        return self.verify.is_present(self.div_edit_modal)

    def is_present_cmb_account_name_field(self):
        # This is the function to perform verifyIsElementPresent on web element cmb_account_name_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_account_name_field, timeout=30000)
        return self.verify.is_present(self.cmb_account_name_field)

    def is_present_cmb_contact_name_field(self):
        # This is the function to perform verifyIsElementPresent on web element cmb_contact_name_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_contact_name_field, timeout=30000)
        return self.verify.is_present(self.cmb_contact_name_field)

    def is_present_cmb_status_dropdown(self):
        # This is the function to perform verifyIsElementPresent on web element cmb_status_dropdown
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_status_dropdown, timeout=30000)
        return self.verify.is_present(self.cmb_status_dropdown)

    def is_present_cmb_case_origin_dropdown(self):
        # This is the function to perform verifyIsElementPresent on web element cmb_case_origin_dropdown
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_case_origin_dropdown, timeout=30000)
        return self.verify.is_present(self.cmb_case_origin_dropdown)

    def is_present_cmb_priority_dropdown(self):
        # This is the function to perform verifyIsElementPresent on web element cmb_priority_dropdown
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_priority_dropdown, timeout=30000)
        return self.verify.is_present(self.cmb_priority_dropdown)

    def is_present_cmb_type_dropdown(self):
        # This is the function to perform verifyIsElementPresent on web element cmb_type_dropdown
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_type_dropdown, timeout=30000)
        return self.verify.is_present(self.cmb_type_dropdown)

    def is_present_cmb_case_reason_dropdown(self):
        # This is the function to perform verifyIsElementPresent on web element cmb_case_reason_dropdown
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_case_reason_dropdown, timeout=30000)
        return self.verify.is_present(self.cmb_case_reason_dropdown)

    def is_present_tb_subject_field(self):
        # This is the function to perform verifyIsElementPresent on web element tb_subject_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_subject_field, timeout=30000)
        return self.verify.is_present(self.tb_subject_field)

    def is_value_tb_subject_field(self, value):
        # This is the function to perform verifyElementValue on web element tb_subject_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_subject_field, timeout=30000)
        return self.verify.is_value(self.tb_subject_field, value)

    def is_present_tb_description_field(self):
        # This is the function to perform verifyIsElementPresent on web element tb_description_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_description_field, timeout=30000)
        return self.verify.is_present(self.tb_description_field)

    def is_present_tb_internal_comments_field(self):
        # This is the function to perform verifyIsElementPresent on web element tb_internal_comments_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_internal_comments_field, timeout=30000)
        return self.verify.is_present(self.tb_internal_comments_field)

    def is_present_btn_save_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_save_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_save_button, timeout=30000)
        return self.verify.is_present(self.btn_save_button)

    def is_text_btn_save_button(self, text):
        # This is the function to perform verifyElementText on web element btn_save_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_save_button, timeout=30000)
        return self.verify.is_text(self.btn_save_button, text)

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

