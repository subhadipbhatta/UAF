from projects.project_playwright_bdd.pageobjects.pw_actions.DashboardPage import DashboardPage


class DashboardPageVerification(DashboardPage):
    def __init__(self, page):
        super(DashboardPageVerification, self).__init__(page)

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


