from collab.ui.base.base_page_playwright import BasePagePlaywright


class NewPatientFormPage(BasePagePlaywright):
    lb_form_heading = "role|heading[name='New Account: Person Account']"
    cmb_salutation_combobox = "role|combobox[name='Salutation']"
    tb_first_name_field = "role|textbox[name='First Name']"
    tb_last_name_field = "role|textbox[name='Last Name']"
    tb_phone_field = "role|textbox[name='Phone']"
    tb_email_field = "role|textbox[name='Email']"
    tb_fax_field = "role|textbox[name='Fax']"
    tb_website_field = "role|textbox[name='Website']"
    cmb_type_combobox = "role|combobox[name='Type']"
    cmb_industry_combobox = "role|combobox[name='Industry']"
    tb_description_field = "role|textbox[name='Description']"
    tb_billing_street_field = "role|textbox[name='Billing Street']"
    tb_billing_city_field = "role|textbox[name='Billing City']"
    tb_billing_zip_field = "role|textbox[name='Billing Zip/Postal Code']"
    cmb_billing_state_combobox = "role|combobox[name='Billing State/Province']"
    cmb_billing_country_combobox = "role|combobox[name='Billing Country']"
    btn_cancel_button = "role|button[name='Cancel']"
    btn_save_and_new_button = "role|button[name='Save & New']"
    btn_save_button = "role|button[name='Save']"
    btn_cancel_and_close_button = "role|button[name='Cancel and close']"

    def __init__(self, page):
        super(NewPatientFormPage, self).__init__(page)

    def get_text_lb_form_heading(self):
        # This is the function to perform getText on web element lb_form_heading
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_form_heading, timeout=30000)
        return self.do.get_text_first(self.lb_form_heading)

    def click_cmb_salutation_combobox(self):
        # This is the function to perform click on web element cmb_salutation_combobox
        self.do.click_first(self.cmb_salutation_combobox)
        return self

    def select_option_by_click_cmb_salutation_combobox(self):
        # This is the function to perform selectOption on web element cmb_salutation_combobox
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_salutation_combobox, timeout=30000)
        # Using first locator chaining
        self.do.select_option_by_click(self.cmb_salutation_combobox)
        return self

    def get_selected_option_text_cmb_salutation_combobox(self):
        # This is the function to perform getSelectedOption on web element cmb_salutation_combobox
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_salutation_combobox, timeout=30000)
        # Using first locator chaining
        return self.do.get_selected_option_text(self.cmb_salutation_combobox)

    def input_text_tb_first_name_field(self, text):
        # This is the function to perform setText on web element tb_first_name_field
        # Using first locator chaining
        self.do.input_text(self.tb_first_name_field, text)
        return self

    def get_value_tb_first_name_field(self):
        # This is the function to perform getValue on web element tb_first_name_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_first_name_field, timeout=30000)
        # Using first locator chaining
        return self.do.get_value(self.tb_first_name_field)

    def clear_value_tb_first_name_field(self):
        # This is the function to perform clearText on web element tb_first_name_field
        # Using first locator chaining
        self.do.clear_value(self.tb_first_name_field)
        return self

    def input_text_tb_last_name_field(self, text):
        # This is the function to perform setText on web element tb_last_name_field
        # Using first locator chaining
        self.do.input_text(self.tb_last_name_field, text)
        return self

    def get_value_tb_last_name_field(self):
        # This is the function to perform getValue on web element tb_last_name_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_last_name_field, timeout=30000)
        # Using first locator chaining
        return self.do.get_value(self.tb_last_name_field)

    def clear_value_tb_last_name_field(self):
        # This is the function to perform clearText on web element tb_last_name_field
        # Using first locator chaining
        self.do.clear_value(self.tb_last_name_field)
        return self

    def input_text_tb_phone_field(self, text):
        # This is the function to perform setText on web element tb_phone_field
        # Using first locator chaining
        self.do.input_text(self.tb_phone_field, text)
        return self

    def get_value_tb_phone_field(self):
        # This is the function to perform getValue on web element tb_phone_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_phone_field, timeout=30000)
        # Using first locator chaining
        return self.do.get_value(self.tb_phone_field)

    def clear_value_tb_phone_field(self):
        # This is the function to perform clearText on web element tb_phone_field
        # Using first locator chaining
        self.do.clear_value(self.tb_phone_field)
        return self

    def input_text_tb_email_field(self, text):
        # This is the function to perform setText on web element tb_email_field
        # Using first locator chaining
        self.do.input_text(self.tb_email_field, text)
        return self

    def get_value_tb_email_field(self):
        # This is the function to perform getValue on web element tb_email_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_email_field, timeout=30000)
        # Using first locator chaining
        return self.do.get_value(self.tb_email_field)

    def clear_value_tb_email_field(self):
        # This is the function to perform clearText on web element tb_email_field
        # Using first locator chaining
        self.do.clear_value(self.tb_email_field)
        return self

    def input_text_tb_fax_field(self, text):
        # This is the function to perform setText on web element tb_fax_field
        # Using first locator chaining
        self.do.input_text(self.tb_fax_field, text)
        return self

    def get_value_tb_fax_field(self):
        # This is the function to perform getValue on web element tb_fax_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_fax_field, timeout=30000)
        # Using first locator chaining
        return self.do.get_value(self.tb_fax_field)

    def clear_value_tb_fax_field(self):
        # This is the function to perform clearText on web element tb_fax_field
        # Using first locator chaining
        self.do.clear_value(self.tb_fax_field)
        return self

    def input_text_tb_website_field(self, text):
        # This is the function to perform setText on web element tb_website_field
        # Using first locator chaining
        self.do.input_text(self.tb_website_field, text)
        return self

    def get_value_tb_website_field(self):
        # This is the function to perform getValue on web element tb_website_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_website_field, timeout=30000)
        # Using first locator chaining
        return self.do.get_value(self.tb_website_field)

    def clear_value_tb_website_field(self):
        # This is the function to perform clearText on web element tb_website_field
        # Using first locator chaining
        self.do.clear_value(self.tb_website_field)
        return self

    def click_cmb_type_combobox(self):
        # This is the function to perform click on web element cmb_type_combobox
        self.do.click_first(self.cmb_type_combobox)
        return self

    def select_option_by_click_cmb_type_combobox(self):
        # This is the function to perform selectOption on web element cmb_type_combobox
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_type_combobox, timeout=30000)
        # Using first locator chaining
        self.do.select_option_by_click(self.cmb_type_combobox)
        return self

    def get_selected_option_text_cmb_type_combobox(self):
        # This is the function to perform getSelectedOption on web element cmb_type_combobox
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_type_combobox, timeout=30000)
        # Using first locator chaining
        return self.do.get_selected_option_text(self.cmb_type_combobox)

    def click_cmb_industry_combobox(self):
        # This is the function to perform click on web element cmb_industry_combobox
        self.do.click_first(self.cmb_industry_combobox)
        return self

    def select_option_by_click_cmb_industry_combobox(self):
        # This is the function to perform selectOption on web element cmb_industry_combobox
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_industry_combobox, timeout=30000)
        # Using first locator chaining
        self.do.select_option_by_click(self.cmb_industry_combobox)
        return self

    def get_selected_option_text_cmb_industry_combobox(self):
        # This is the function to perform getSelectedOption on web element cmb_industry_combobox
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_industry_combobox, timeout=30000)
        # Using first locator chaining
        return self.do.get_selected_option_text(self.cmb_industry_combobox)

    def input_text_tb_description_field(self, text):
        # This is the function to perform setText on web element tb_description_field
        # Using first locator chaining
        self.do.input_text(self.tb_description_field, text)
        return self

    def get_value_tb_description_field(self):
        # This is the function to perform getValue on web element tb_description_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_description_field, timeout=30000)
        # Using first locator chaining
        return self.do.get_value(self.tb_description_field)

    def clear_value_tb_description_field(self):
        # This is the function to perform clearText on web element tb_description_field
        # Using first locator chaining
        self.do.clear_value(self.tb_description_field)
        return self

    def input_text_tb_billing_street_field(self, text):
        # This is the function to perform setText on web element tb_billing_street_field
        # Using first locator chaining
        self.do.input_text(self.tb_billing_street_field, text)
        return self

    def get_value_tb_billing_street_field(self):
        # This is the function to perform getValue on web element tb_billing_street_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_billing_street_field, timeout=30000)
        # Using first locator chaining
        return self.do.get_value(self.tb_billing_street_field)

    def clear_value_tb_billing_street_field(self):
        # This is the function to perform clearText on web element tb_billing_street_field
        # Using first locator chaining
        self.do.clear_value(self.tb_billing_street_field)
        return self

    def input_text_tb_billing_city_field(self, text):
        # This is the function to perform setText on web element tb_billing_city_field
        # Using first locator chaining
        self.do.input_text(self.tb_billing_city_field, text)
        return self

    def get_value_tb_billing_city_field(self):
        # This is the function to perform getValue on web element tb_billing_city_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_billing_city_field, timeout=30000)
        # Using first locator chaining
        return self.do.get_value(self.tb_billing_city_field)

    def clear_value_tb_billing_city_field(self):
        # This is the function to perform clearText on web element tb_billing_city_field
        # Using first locator chaining
        self.do.clear_value(self.tb_billing_city_field)
        return self

    def input_text_tb_billing_zip_field(self, text):
        # This is the function to perform setText on web element tb_billing_zip_field
        # Using first locator chaining
        self.do.input_text(self.tb_billing_zip_field, text)
        return self

    def get_value_tb_billing_zip_field(self):
        # This is the function to perform getValue on web element tb_billing_zip_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_billing_zip_field, timeout=30000)
        # Using first locator chaining
        return self.do.get_value(self.tb_billing_zip_field)

    def clear_value_tb_billing_zip_field(self):
        # This is the function to perform clearText on web element tb_billing_zip_field
        # Using first locator chaining
        self.do.clear_value(self.tb_billing_zip_field)
        return self

    def click_cmb_billing_state_combobox(self):
        # This is the function to perform click on web element cmb_billing_state_combobox
        self.do.click_first(self.cmb_billing_state_combobox)
        return self

    def select_option_by_click_cmb_billing_state_combobox(self):
        # This is the function to perform selectOption on web element cmb_billing_state_combobox
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_billing_state_combobox, timeout=30000)
        # Using first locator chaining
        self.do.select_option_by_click(self.cmb_billing_state_combobox)
        return self

    def get_selected_option_text_cmb_billing_state_combobox(self):
        # This is the function to perform getSelectedOption on web element cmb_billing_state_combobox
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_billing_state_combobox, timeout=30000)
        # Using first locator chaining
        return self.do.get_selected_option_text(self.cmb_billing_state_combobox)

    def click_cmb_billing_country_combobox(self):
        # This is the function to perform click on web element cmb_billing_country_combobox
        self.do.click_first(self.cmb_billing_country_combobox)
        return self

    def select_option_by_click_cmb_billing_country_combobox(self):
        # This is the function to perform selectOption on web element cmb_billing_country_combobox
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_billing_country_combobox, timeout=30000)
        # Using first locator chaining
        self.do.select_option_by_click(self.cmb_billing_country_combobox)
        return self

    def get_selected_option_text_cmb_billing_country_combobox(self):
        # This is the function to perform getSelectedOption on web element cmb_billing_country_combobox
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_billing_country_combobox, timeout=30000)
        # Using first locator chaining
        return self.do.get_selected_option_text(self.cmb_billing_country_combobox)

    def click_btn_cancel_button(self):
        # This is the function to perform click on web element btn_cancel_button
        self.do.click_first(self.btn_cancel_button)
        return self

    def click_btn_save_and_new_button(self):
        # This is the function to perform click on web element btn_save_and_new_button
        self.do.click_first(self.btn_save_and_new_button)
        return self

    def click_btn_save_button(self):
        # This is the function to perform click on web element btn_save_button
        self.do.click_first(self.btn_save_button)
        return self

    def click_btn_cancel_and_close_button(self):
        # This is the function to perform click on web element btn_cancel_and_close_button
        self.do.click_first(self.btn_cancel_and_close_button)
        return self

    def is_present_lb_form_heading(self):
        # This is the function to perform verifyIsElementPresent on web element lb_form_heading
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_form_heading, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.lb_form_heading)

    def is_text_lb_form_heading(self, text):
        # This is the function to perform verifyElementText on web element lb_form_heading
        # Wait for element to be visible
        self.do.wait_for_visible(self.lb_form_heading, timeout=30000)
        # Using first locator chaining
        return self.verify.is_text(self.lb_form_heading, text)

    def is_present_cmb_salutation_combobox(self):
        # This is the function to perform verifyIsElementPresent on web element cmb_salutation_combobox
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_salutation_combobox, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.cmb_salutation_combobox)

    def is_option_selected_text_cmb_salutation_combobox(self, text):
        # This is the function to perform verifySelectedOption on web element cmb_salutation_combobox
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_salutation_combobox, timeout=30000)
        # Using first locator chaining
        return self.verify.is_option_selected_text(self.cmb_salutation_combobox, text)

    def is_present_tb_first_name_field(self):
        # This is the function to perform verifyIsElementPresent on web element tb_first_name_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_first_name_field, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.tb_first_name_field)

    def is_value_tb_first_name_field(self, value):
        # This is the function to perform verifyElementValue on web element tb_first_name_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_first_name_field, timeout=30000)
        # Using first locator chaining
        return self.verify.is_value(self.tb_first_name_field, value)

    def is_present_tb_last_name_field(self):
        # This is the function to perform verifyIsElementPresent on web element tb_last_name_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_last_name_field, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.tb_last_name_field)

    def is_value_tb_last_name_field(self, value):
        # This is the function to perform verifyElementValue on web element tb_last_name_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_last_name_field, timeout=30000)
        # Using first locator chaining
        return self.verify.is_value(self.tb_last_name_field, value)

    def is_present_tb_phone_field(self):
        # This is the function to perform verifyIsElementPresent on web element tb_phone_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_phone_field, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.tb_phone_field)

    def is_value_tb_phone_field(self, value):
        # This is the function to perform verifyElementValue on web element tb_phone_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_phone_field, timeout=30000)
        # Using first locator chaining
        return self.verify.is_value(self.tb_phone_field, value)

    def is_present_tb_email_field(self):
        # This is the function to perform verifyIsElementPresent on web element tb_email_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_email_field, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.tb_email_field)

    def is_value_tb_email_field(self, value):
        # This is the function to perform verifyElementValue on web element tb_email_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_email_field, timeout=30000)
        # Using first locator chaining
        return self.verify.is_value(self.tb_email_field, value)

    def is_present_tb_fax_field(self):
        # This is the function to perform verifyIsElementPresent on web element tb_fax_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_fax_field, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.tb_fax_field)

    def is_value_tb_fax_field(self, value):
        # This is the function to perform verifyElementValue on web element tb_fax_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_fax_field, timeout=30000)
        # Using first locator chaining
        return self.verify.is_value(self.tb_fax_field, value)

    def is_present_tb_website_field(self):
        # This is the function to perform verifyIsElementPresent on web element tb_website_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_website_field, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.tb_website_field)

    def is_value_tb_website_field(self, value):
        # This is the function to perform verifyElementValue on web element tb_website_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_website_field, timeout=30000)
        # Using first locator chaining
        return self.verify.is_value(self.tb_website_field, value)

    def is_present_cmb_type_combobox(self):
        # This is the function to perform verifyIsElementPresent on web element cmb_type_combobox
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_type_combobox, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.cmb_type_combobox)

    def is_option_selected_text_cmb_type_combobox(self, text):
        # This is the function to perform verifySelectedOption on web element cmb_type_combobox
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_type_combobox, timeout=30000)
        # Using first locator chaining
        return self.verify.is_option_selected_text(self.cmb_type_combobox, text)

    def is_present_cmb_industry_combobox(self):
        # This is the function to perform verifyIsElementPresent on web element cmb_industry_combobox
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_industry_combobox, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.cmb_industry_combobox)

    def is_option_selected_text_cmb_industry_combobox(self, text):
        # This is the function to perform verifySelectedOption on web element cmb_industry_combobox
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_industry_combobox, timeout=30000)
        # Using first locator chaining
        return self.verify.is_option_selected_text(self.cmb_industry_combobox, text)

    def is_present_tb_description_field(self):
        # This is the function to perform verifyIsElementPresent on web element tb_description_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_description_field, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.tb_description_field)

    def is_value_tb_description_field(self, value):
        # This is the function to perform verifyElementValue on web element tb_description_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_description_field, timeout=30000)
        # Using first locator chaining
        return self.verify.is_value(self.tb_description_field, value)

    def is_present_tb_billing_street_field(self):
        # This is the function to perform verifyIsElementPresent on web element tb_billing_street_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_billing_street_field, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.tb_billing_street_field)

    def is_value_tb_billing_street_field(self, value):
        # This is the function to perform verifyElementValue on web element tb_billing_street_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_billing_street_field, timeout=30000)
        # Using first locator chaining
        return self.verify.is_value(self.tb_billing_street_field, value)

    def is_present_tb_billing_city_field(self):
        # This is the function to perform verifyIsElementPresent on web element tb_billing_city_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_billing_city_field, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.tb_billing_city_field)

    def is_value_tb_billing_city_field(self, value):
        # This is the function to perform verifyElementValue on web element tb_billing_city_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_billing_city_field, timeout=30000)
        # Using first locator chaining
        return self.verify.is_value(self.tb_billing_city_field, value)

    def is_present_tb_billing_zip_field(self):
        # This is the function to perform verifyIsElementPresent on web element tb_billing_zip_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_billing_zip_field, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.tb_billing_zip_field)

    def is_value_tb_billing_zip_field(self, value):
        # This is the function to perform verifyElementValue on web element tb_billing_zip_field
        # Wait for element to be visible
        self.do.wait_for_visible(self.tb_billing_zip_field, timeout=30000)
        # Using first locator chaining
        return self.verify.is_value(self.tb_billing_zip_field, value)

    def is_present_cmb_billing_state_combobox(self):
        # This is the function to perform verifyIsElementPresent on web element cmb_billing_state_combobox
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_billing_state_combobox, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.cmb_billing_state_combobox)

    def is_option_selected_text_cmb_billing_state_combobox(self, text):
        # This is the function to perform verifySelectedOption on web element cmb_billing_state_combobox
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_billing_state_combobox, timeout=30000)
        # Using first locator chaining
        return self.verify.is_option_selected_text(self.cmb_billing_state_combobox, text)

    def is_present_cmb_billing_country_combobox(self):
        # This is the function to perform verifyIsElementPresent on web element cmb_billing_country_combobox
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_billing_country_combobox, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.cmb_billing_country_combobox)

    def is_option_selected_text_cmb_billing_country_combobox(self, text):
        # This is the function to perform verifySelectedOption on web element cmb_billing_country_combobox
        # Wait for element to be visible
        self.do.wait_for_visible(self.cmb_billing_country_combobox, timeout=30000)
        # Using first locator chaining
        return self.verify.is_option_selected_text(self.cmb_billing_country_combobox, text)

    def is_present_btn_cancel_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_cancel_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_cancel_button, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_cancel_button)

    def is_present_btn_save_and_new_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_save_and_new_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_save_and_new_button, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_save_and_new_button)

    def is_present_btn_save_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_save_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_save_button, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_save_button)

    def is_present_btn_cancel_and_close_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_cancel_and_close_button
        # Wait for element to be visible
        self.do.wait_for_visible(self.btn_cancel_and_close_button, timeout=30000)
        # Using first locator chaining
        return self.verify.is_present(self.btn_cancel_and_close_button)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

