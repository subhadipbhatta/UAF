from collab.ui.base.base_page_playwright import BasePagePlaywright


class CarePlanTabPage(BasePagePlaywright):
    btn_care_plan_menu_item = "role|menuitem[name='Care Plan']"
    btn_new_care_plan_button = "role|button[name='New Care Plan']"
    cmb_care_plan_status_combobox = "role|combobox[name='Care Plan Status']"
    btn_refresh_button = "role|button[name='Refresh']"
    btn_care_plan_tab = "role|tab[name='Care Plan']"

    def __init__(self, page):
        super(CarePlanTabPage, self).__init__(page)

    def click_btn_care_plan_menu_item(self):
        # This is the function to perform click on web element btn_care_plan_menu_item
        self.do.click(self.btn_care_plan_menu_item)
        return self

    def get_text_btn_care_plan_menu_item(self):
        # This is the function to perform getText on web element btn_care_plan_menu_item
        return self.do.get_text(self.btn_care_plan_menu_item)

    def get_attribute_btn_care_plan_menu_item(self, attribute):
        # This is the function to perform getAttribute on web element btn_care_plan_menu_item
        return self.do.get_attribute(self.btn_care_plan_menu_item, attribute)

    def click_btn_new_care_plan_button(self):
        # This is the function to perform click on web element btn_new_care_plan_button
        self.do.click(self.btn_new_care_plan_button)
        return self

    def get_text_btn_new_care_plan_button(self):
        # This is the function to perform getText on web element btn_new_care_plan_button
        return self.do.get_text(self.btn_new_care_plan_button)

    def get_attribute_btn_new_care_plan_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_new_care_plan_button
        return self.do.get_attribute(self.btn_new_care_plan_button, attribute)

    def drop_down_select_item_by_value_cmb_care_plan_status_combobox(self, value):
        # This is the function to perform selectByValue on web element cmb_care_plan_status_combobox
        self.do.drop_down_select_item_by_value(self.cmb_care_plan_status_combobox, value)
        return self

    def drop_down_select_item_by_text_cmb_care_plan_status_combobox(self, text):
        # This is the function to perform selectByText on web element cmb_care_plan_status_combobox
        self.do.drop_down_select_item_by_text(self.cmb_care_plan_status_combobox, text)
        return self

    def combo_box_get_all_selected_values_cmb_care_plan_status_combobox(self):
        # This is the function to perform getAllSelectedValues on web element cmb_care_plan_status_combobox
        return self.do.combo_box_get_all_selected_values(self.cmb_care_plan_status_combobox)

    def click_btn_refresh_button(self):
        # This is the function to perform click on web element btn_refresh_button
        self.do.click(self.btn_refresh_button)
        return self

    def get_text_btn_refresh_button(self):
        # This is the function to perform getText on web element btn_refresh_button
        return self.do.get_text(self.btn_refresh_button)

    def get_attribute_btn_refresh_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_refresh_button
        return self.do.get_attribute(self.btn_refresh_button, attribute)

    def click_btn_care_plan_tab(self):
        # This is the function to perform click on web element btn_care_plan_tab
        self.do.click(self.btn_care_plan_tab)
        return self

    def get_text_btn_care_plan_tab(self):
        # This is the function to perform getText on web element btn_care_plan_tab
        return self.do.get_text(self.btn_care_plan_tab)

    def get_attribute_btn_care_plan_tab(self, attribute):
        # This is the function to perform getAttribute on web element btn_care_plan_tab
        return self.do.get_attribute(self.btn_care_plan_tab, attribute)

    def is_present_btn_care_plan_menu_item(self):
        # This is the function to perform verifyIsElementPresent on web element btn_care_plan_menu_item
        return self.verify.is_present(self.btn_care_plan_menu_item)

    def is_text_btn_care_plan_menu_item(self, text):
        # This is the function to perform verifyElementText on web element btn_care_plan_menu_item
        return self.verify.is_text(self.btn_care_plan_menu_item, text)

    def is_present_btn_new_care_plan_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_new_care_plan_button
        return self.verify.is_present(self.btn_new_care_plan_button)

    def is_text_btn_new_care_plan_button(self, text):
        # This is the function to perform verifyElementText on web element btn_new_care_plan_button
        return self.verify.is_text(self.btn_new_care_plan_button, text)

    def is_present_cmb_care_plan_status_combobox(self):
        # This is the function to perform verifyIsElementPresent on web element cmb_care_plan_status_combobox
        return self.verify.is_present(self.cmb_care_plan_status_combobox)

    def is_present_btn_refresh_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_refresh_button
        return self.verify.is_present(self.btn_refresh_button)

    def is_text_btn_refresh_button(self, text):
        # This is the function to perform verifyElementText on web element btn_refresh_button
        return self.verify.is_text(self.btn_refresh_button, text)

    def is_present_btn_care_plan_tab(self):
        # This is the function to perform verifyIsElementPresent on web element btn_care_plan_tab
        return self.verify.is_present(self.btn_care_plan_tab)

    def is_text_btn_care_plan_tab(self, text):
        # This is the function to perform verifyElementText on web element btn_care_plan_tab
        return self.verify.is_text(self.btn_care_plan_tab, text)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

