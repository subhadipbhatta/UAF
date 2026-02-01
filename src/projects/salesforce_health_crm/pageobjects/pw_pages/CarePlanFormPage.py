from collab.ui.base.base_page_playwright import BasePagePlaywright


class CarePlanFormPage(BasePagePlaywright):
    tb_care_plan_name_field = "css_selector|label:has-text('Care Plan Name') ~ input"
    cmb_status_combobox = "role|combobox[name='Status']"
    opt_status_option_dynamic_dynamic = "role|option[name='{}']"
    tb_patient_lookup_field = "css_selector|label:has-text('Patient') ~ div input"
    btn_save_button = "role|button[name='Save']"
    btn_save_and_new_button = "role|button[name='Save & New']"
    btn_cancel_button = "role|button[name='Cancel']"
    dlg_modal_dialog = "role|dialog"

    def __init__(self, page):
        super(CarePlanFormPage, self).__init__(page)

    def input_text_tb_care_plan_name_field(self, text):
        # This is the function to perform setText on web element tb_care_plan_name_field
        # Using first locator chaining
        self.do.input_text(self.tb_care_plan_name_field, text)
        return self

    def get_value_tb_care_plan_name_field(self):
        # This is the function to perform getValue on web element tb_care_plan_name_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_care_plan_name_field, timeout=30000)
        # Using first locator chaining
        return self.do.get_value(self.tb_care_plan_name_field)

    def clear_value_tb_care_plan_name_field(self):
        # This is the function to perform clearText on web element tb_care_plan_name_field
        # Using first locator chaining
        self.do.clear_value(self.tb_care_plan_name_field)
        return self

    def click_cmb_status_combobox(self):
        # This is the function to perform click on web element cmb_status_combobox
        self.do.click_first(self.cmb_status_combobox)
        return self

    def select_option_by_click_cmb_status_combobox(self):
        # This is the function to perform selectOption on web element cmb_status_combobox
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_status_combobox, timeout=30000)
        # Using first locator chaining
        self.do.select_option_by_click(self.cmb_status_combobox)
        return self

    def get_selected_option_text_cmb_status_combobox(self):
        # This is the function to perform getSelectedOption on web element cmb_status_combobox
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_status_combobox, timeout=30000)
        # Using first locator chaining
        return self.do.get_selected_option_text(self.cmb_status_combobox)

    def click_opt_status_option_dynamic_dynamic(self, status_value):
        # This is the function to perform click on web element opt_status_option_dynamic_dynamic
        self.do.click_first(self.opt_status_option_dynamic_dynamic.format(status_value))
        return self

    def input_text_tb_patient_lookup_field(self, text):
        # This is the function to perform setText on web element tb_patient_lookup_field
        # Using first locator chaining
        self.do.input_text(self.tb_patient_lookup_field, text)
        return self

    def get_value_tb_patient_lookup_field(self):
        # This is the function to perform getValue on web element tb_patient_lookup_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_patient_lookup_field, timeout=30000)
        # Using first locator chaining
        return self.do.get_value(self.tb_patient_lookup_field)

    def clear_value_tb_patient_lookup_field(self):
        # This is the function to perform clearText on web element tb_patient_lookup_field
        # Using first locator chaining
        self.do.clear_value(self.tb_patient_lookup_field)
        return self

    def click_btn_save_button(self):
        # This is the function to perform click on web element btn_save_button
        self.do.click_first(self.btn_save_button)
        return self

    def click_btn_save_and_new_button(self):
        # This is the function to perform click on web element btn_save_and_new_button
        self.do.click_first(self.btn_save_and_new_button)
        return self

    def click_btn_cancel_button(self):
        # This is the function to perform click on web element btn_cancel_button
        self.do.click_first(self.btn_cancel_button)
        return self

    def get_text_dlg_modal_dialog(self):
        # This is the function to perform getText on web element dlg_modal_dialog
        # Wait for element to be visible
        self.do.wait_for_visible(self.dlg_modal_dialog, timeout=30000)
        return self.do.get_text_first(self.dlg_modal_dialog)

    def is_dialog_open_dlg_modal_dialog(self):
        # This is the function to perform isOpen on web element dlg_modal_dialog
        # Wait for element to be visible
        self.do.wait_for_visible(self.dlg_modal_dialog, timeout=30000)
        # Using first locator chaining
        return self.do.is_dialog_open(self.dlg_modal_dialog)

    def is_present_tb_care_plan_name_field(self):
        # This is the function to perform verifyIsElementPresent on web element tb_care_plan_name_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_care_plan_name_field, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.tb_care_plan_name_field)

    def is_value_tb_care_plan_name_field(self, value):
        # This is the function to perform verifyElementValue on web element tb_care_plan_name_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_care_plan_name_field, timeout=30000)
        # Using first locator chaining
        return self.verify.is_value(self.tb_care_plan_name_field, value)

    def is_present_cmb_status_combobox(self):
        # This is the function to perform verifyIsElementPresent on web element cmb_status_combobox
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_status_combobox, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.cmb_status_combobox)

    def is_option_selected_text_cmb_status_combobox(self, text):
        # This is the function to perform verifySelectedOption on web element cmb_status_combobox
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_status_combobox, timeout=30000)
        # Using first locator chaining
        return self.verify.is_option_selected_text(self.cmb_status_combobox, text)

    def is_present_opt_status_option_dynamic_dynamic(self, status_value):
        # This is the function to perform verifyIsElementPresent on web element opt_status_option_dynamic_dynamic
        # Wait for element to be visible
        self.do.wait_for_visible(self.opt_status_option_dynamic_dynamic.format(status_value), timeout=15000)
        # Using first locator chaining
        return self.verify.is_present(self.opt_status_option_dynamic_dynamic.format(status_value))

    def is_present_tb_patient_lookup_field(self):
        # This is the function to perform verifyIsElementPresent on web element tb_patient_lookup_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_patient_lookup_field, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.tb_patient_lookup_field)

    def is_present_btn_save_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_save_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_save_button, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_save_button)

    def is_present_btn_save_and_new_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_save_and_new_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_save_and_new_button, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_save_and_new_button)

    def is_present_btn_cancel_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_cancel_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_cancel_button, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_cancel_button)

    def is_present_dlg_modal_dialog(self):
        # This is the function to perform verifyIsElementPresent on web element dlg_modal_dialog
        # Wait for element to be visible
        self.do.wait_for_visible(self.dlg_modal_dialog, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.dlg_modal_dialog)

    def is_dialog_open_dlg_modal_dialog(self):
        # This is the function to perform verifyIsOpen on web element dlg_modal_dialog
        # Wait for element to be visible
        self.do.wait_for_visible(self.dlg_modal_dialog, timeout=30000)
        # Using first locator chaining
        return self.verify.is_dialog_open(self.dlg_modal_dialog)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

