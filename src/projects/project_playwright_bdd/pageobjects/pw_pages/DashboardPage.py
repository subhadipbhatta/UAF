from collab.ui.base.base_page_playwright import BasePagePlaywright


class DashboardPage(BasePagePlaywright):
    tb_search_input = "css_selector|input[name='search']"
    btn_submit_button = "css_selector|button[type='submit']"
    tb_name_input = "css_selector|input[name='name']"
    tb_title_input = "css_selector|input[name='title']"
    ta_description_textarea = "css_selector|textarea[name='description']"
    tb_category_input = "css_selector|input[name='category']"
    btn_load_data_button = "css_selector|button.load-data"
    div_data_container = "css_selector|.data-container"
    div_user_list = "css_selector|.user-list"
    div_error_message = "css_selector|.error-message"
    div_success_message = "css_selector|.success-message"

    def __init__(self, page):
        super(DashboardPage, self).__init__(page)

    def input_text_tb_search_input(self, text):
        # This is the function to perform setText on web element tb_search_input
        self.do.input_text(self.tb_search_input, text)
        return self

    def get_value_tb_search_input(self):
        # This is the function to perform getValue on web element tb_search_input
        return self.do.get_value(self.tb_search_input)

    def clear_value_tb_search_input(self):
        # This is the function to perform clearText on web element tb_search_input
        self.do.clear_value(self.tb_search_input)
        return self

    def get_attribute_tb_search_input(self, attribute):
        # This is the function to perform getAttribute on web element tb_search_input
        return self.do.get_attribute(self.tb_search_input, attribute)

    def click_btn_submit_button(self):
        # This is the function to perform click on web element btn_submit_button
        self.do.click(self.btn_submit_button)
        return self

    def get_text_btn_submit_button(self):
        # This is the function to perform getText on web element btn_submit_button
        return self.do.get_text(self.btn_submit_button)

    def get_attribute_btn_submit_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_submit_button
        return self.do.get_attribute(self.btn_submit_button, attribute)

    def input_text_tb_name_input(self, text):
        # This is the function to perform setText on web element tb_name_input
        self.do.input_text(self.tb_name_input, text)
        return self

    def get_value_tb_name_input(self):
        # This is the function to perform getValue on web element tb_name_input
        return self.do.get_value(self.tb_name_input)

    def clear_value_tb_name_input(self):
        # This is the function to perform clearText on web element tb_name_input
        self.do.clear_value(self.tb_name_input)
        return self

    def get_attribute_tb_name_input(self, attribute):
        # This is the function to perform getAttribute on web element tb_name_input
        return self.do.get_attribute(self.tb_name_input, attribute)

    def input_text_tb_title_input(self, text):
        # This is the function to perform setText on web element tb_title_input
        self.do.input_text(self.tb_title_input, text)
        return self

    def get_value_tb_title_input(self):
        # This is the function to perform getValue on web element tb_title_input
        return self.do.get_value(self.tb_title_input)

    def clear_value_tb_title_input(self):
        # This is the function to perform clearText on web element tb_title_input
        self.do.clear_value(self.tb_title_input)
        return self

    def get_attribute_tb_title_input(self, attribute):
        # This is the function to perform getAttribute on web element tb_title_input
        return self.do.get_attribute(self.tb_title_input, attribute)

    def input_text_ta_description_textarea(self, text):
        # This is the function to perform setText on web element ta_description_textarea
        self.do.input_text(self.ta_description_textarea, text)
        return self

    def get_value_ta_description_textarea(self):
        # This is the function to perform getValue on web element ta_description_textarea
        return self.do.get_value(self.ta_description_textarea)

    def clear_value_ta_description_textarea(self):
        # This is the function to perform clearText on web element ta_description_textarea
        self.do.clear_value(self.ta_description_textarea)
        return self

    def input_text_tb_category_input(self, text):
        # This is the function to perform setText on web element tb_category_input
        self.do.input_text(self.tb_category_input, text)
        return self

    def get_value_tb_category_input(self):
        # This is the function to perform getValue on web element tb_category_input
        return self.do.get_value(self.tb_category_input)

    def clear_value_tb_category_input(self):
        # This is the function to perform clearText on web element tb_category_input
        self.do.clear_value(self.tb_category_input)
        return self

    def get_attribute_tb_category_input(self, attribute):
        # This is the function to perform getAttribute on web element tb_category_input
        return self.do.get_attribute(self.tb_category_input, attribute)

    def click_btn_load_data_button(self):
        # This is the function to perform click on web element btn_load_data_button
        self.do.click(self.btn_load_data_button)
        return self

    def get_text_btn_load_data_button(self):
        # This is the function to perform getText on web element btn_load_data_button
        return self.do.get_text(self.btn_load_data_button)

    def get_attribute_btn_load_data_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_load_data_button
        return self.do.get_attribute(self.btn_load_data_button, attribute)

    def get_text_div_data_container(self):
        # This is the function to perform getText on web element div_data_container
        return self.do.get_text(self.div_data_container)

    def get_attribute_div_data_container(self, attribute):
        # This is the function to perform getAttribute on web element div_data_container
        return self.do.get_attribute(self.div_data_container, attribute)

    def get_text_div_user_list(self):
        # This is the function to perform getText on web element div_user_list
        return self.do.get_text(self.div_user_list)

    def get_attribute_div_user_list(self, attribute):
        # This is the function to perform getAttribute on web element div_user_list
        return self.do.get_attribute(self.div_user_list, attribute)

    def get_text_div_error_message(self):
        # This is the function to perform getText on web element div_error_message
        return self.do.get_text(self.div_error_message)

    def get_attribute_div_error_message(self, attribute):
        # This is the function to perform getAttribute on web element div_error_message
        return self.do.get_attribute(self.div_error_message, attribute)

    def get_text_div_success_message(self):
        # This is the function to perform getText on web element div_success_message
        return self.do.get_text(self.div_success_message)

    def get_attribute_div_success_message(self, attribute):
        # This is the function to perform getAttribute on web element div_success_message
        return self.do.get_attribute(self.div_success_message, attribute)

    def is_present_tb_search_input(self):
        # This is the function to perform verifyIsElementPresent on web element tb_search_input
        return self.verify.is_present(self.tb_search_input)

    def is_value_tb_search_input(self, value):
        # This is the function to perform verifyElementValue on web element tb_search_input
        return self.verify.is_value(self.tb_search_input, value)

    def is_present_btn_submit_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_submit_button
        return self.verify.is_present(self.btn_submit_button)

    def is_text_btn_submit_button(self, text):
        # This is the function to perform verifyElementText on web element btn_submit_button
        return self.verify.is_text(self.btn_submit_button, text)

    def is_present_tb_name_input(self):
        # This is the function to perform verifyIsElementPresent on web element tb_name_input
        return self.verify.is_present(self.tb_name_input)

    def is_value_tb_name_input(self, value):
        # This is the function to perform verifyElementValue on web element tb_name_input
        return self.verify.is_value(self.tb_name_input, value)

    def is_present_tb_title_input(self):
        # This is the function to perform verifyIsElementPresent on web element tb_title_input
        return self.verify.is_present(self.tb_title_input)

    def is_value_tb_title_input(self, value):
        # This is the function to perform verifyElementValue on web element tb_title_input
        return self.verify.is_value(self.tb_title_input, value)

    def is_present_ta_description_textarea(self):
        # This is the function to perform verifyIsElementPresent on web element ta_description_textarea
        return self.verify.is_present(self.ta_description_textarea)

    def is_value_ta_description_textarea(self, value):
        # This is the function to perform verifyElementValue on web element ta_description_textarea
        return self.verify.is_value(self.ta_description_textarea, value)

    def is_present_tb_category_input(self):
        # This is the function to perform verifyIsElementPresent on web element tb_category_input
        return self.verify.is_present(self.tb_category_input)

    def is_value_tb_category_input(self, value):
        # This is the function to perform verifyElementValue on web element tb_category_input
        return self.verify.is_value(self.tb_category_input, value)

    def is_present_btn_load_data_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_load_data_button
        return self.verify.is_present(self.btn_load_data_button)

    def is_present_div_data_container(self):
        # This is the function to perform verifyIsElementPresent on web element div_data_container
        return self.verify.is_present(self.div_data_container)

    def is_present_div_user_list(self):
        # This is the function to perform verifyIsElementPresent on web element div_user_list
        return self.verify.is_present(self.div_user_list)

    def is_present_div_error_message(self):
        # This is the function to perform verifyIsElementPresent on web element div_error_message
        return self.verify.is_present(self.div_error_message)

    def is_present_div_success_message(self):
        # This is the function to perform verifyIsElementPresent on web element div_success_message
        return self.verify.is_present(self.div_success_message)


