from collab.ui.base.base_page_playwright import BasePagePlaywright


class InventoryPage(BasePagePlaywright):
    btn_add_backpack_button = "css_selector|[data-test='add-to-cart-sauce-labs-backpack']"
    btn_add_bike_light_button = "css_selector|[data-test='add-to-cart-sauce-labs-bike-light']"
    btn_remove_backpack_button = "css_selector|[data-test='remove-sauce-labs-backpack']"
    btn_remove_bike_light_button = "css_selector|[data-test='remove-sauce-labs-bike-light']"
    link_shopping_cart_link = "css_selector|a.shopping_cart_link"
    lb_cart_badge = "css_selector|span.shopping_cart_badge"
    lb_page_title = "css_selector|span.title"
    div_inventory_list = "css_selector|div.inventory_list"

    def __init__(self, page):
        super(InventoryPage, self).__init__(page)

    def click_btn_add_backpack_button(self):
        # This is the function to perform click on web element btn_add_backpack_button
        self.do.click(self.btn_add_backpack_button)
        return self

    def get_text_btn_add_backpack_button(self):
        # This is the function to perform getText on web element btn_add_backpack_button
        return self.do.get_text(self.btn_add_backpack_button)

    def get_attribute_btn_add_backpack_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_add_backpack_button
        return self.do.get_attribute(self.btn_add_backpack_button, attribute)

    def click_btn_add_bike_light_button(self):
        # This is the function to perform click on web element btn_add_bike_light_button
        self.do.click(self.btn_add_bike_light_button)
        return self

    def get_text_btn_add_bike_light_button(self):
        # This is the function to perform getText on web element btn_add_bike_light_button
        return self.do.get_text(self.btn_add_bike_light_button)

    def get_attribute_btn_add_bike_light_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_add_bike_light_button
        return self.do.get_attribute(self.btn_add_bike_light_button, attribute)

    def click_btn_remove_backpack_button(self):
        # This is the function to perform click on web element btn_remove_backpack_button
        self.do.click(self.btn_remove_backpack_button)
        return self

    def get_text_btn_remove_backpack_button(self):
        # This is the function to perform getText on web element btn_remove_backpack_button
        return self.do.get_text(self.btn_remove_backpack_button)

    def get_attribute_btn_remove_backpack_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_remove_backpack_button
        return self.do.get_attribute(self.btn_remove_backpack_button, attribute)

    def click_btn_remove_bike_light_button(self):
        # This is the function to perform click on web element btn_remove_bike_light_button
        self.do.click(self.btn_remove_bike_light_button)
        return self

    def get_text_btn_remove_bike_light_button(self):
        # This is the function to perform getText on web element btn_remove_bike_light_button
        return self.do.get_text(self.btn_remove_bike_light_button)

    def get_attribute_btn_remove_bike_light_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_remove_bike_light_button
        return self.do.get_attribute(self.btn_remove_bike_light_button, attribute)

    def click_link_shopping_cart_link(self):
        # This is the function to perform click on web element link_shopping_cart_link
        self.do.click(self.link_shopping_cart_link)
        return self

    def get_text_link_shopping_cart_link(self):
        # This is the function to perform getText on web element link_shopping_cart_link
        return self.do.get_text(self.link_shopping_cart_link)

    def get_text_lb_cart_badge(self):
        # This is the function to perform getText on web element lb_cart_badge
        return self.do.get_text(self.lb_cart_badge)

    def get_text_lb_page_title(self):
        # This is the function to perform getText on web element lb_page_title
        return self.do.get_text(self.lb_page_title)

    def get_attribute_div_inventory_list(self, attribute):
        # This is the function to perform getAttribute on web element div_inventory_list
        return self.do.get_attribute(self.div_inventory_list, attribute)

    def is_present_btn_add_backpack_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_add_backpack_button
        return self.verify.is_present(self.btn_add_backpack_button)

    def is_text_btn_add_backpack_button(self, text):
        # This is the function to perform verifyElementText on web element btn_add_backpack_button
        return self.verify.is_text(self.btn_add_backpack_button, text)

    def is_present_btn_add_bike_light_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_add_bike_light_button
        return self.verify.is_present(self.btn_add_bike_light_button)

    def is_text_btn_add_bike_light_button(self, text):
        # This is the function to perform verifyElementText on web element btn_add_bike_light_button
        return self.verify.is_text(self.btn_add_bike_light_button, text)

    def is_present_btn_remove_backpack_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_remove_backpack_button
        return self.verify.is_present(self.btn_remove_backpack_button)

    def is_text_btn_remove_backpack_button(self, text):
        # This is the function to perform verifyElementText on web element btn_remove_backpack_button
        return self.verify.is_text(self.btn_remove_backpack_button, text)

    def is_present_btn_remove_bike_light_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_remove_bike_light_button
        return self.verify.is_present(self.btn_remove_bike_light_button)

    def is_text_btn_remove_bike_light_button(self, text):
        # This is the function to perform verifyElementText on web element btn_remove_bike_light_button
        return self.verify.is_text(self.btn_remove_bike_light_button, text)

    def is_present_link_shopping_cart_link(self):
        # This is the function to perform verifyIsElementPresent on web element link_shopping_cart_link
        return self.verify.is_present(self.link_shopping_cart_link)

    def is_present_lb_cart_badge(self):
        # This is the function to perform verifyIsElementPresent on web element lb_cart_badge
        return self.verify.is_present(self.lb_cart_badge)

    def is_text_lb_cart_badge(self, text):
        # This is the function to perform verifyElementText on web element lb_cart_badge
        return self.verify.is_text(self.lb_cart_badge, text)

    def is_present_lb_page_title(self):
        # This is the function to perform verifyIsElementPresent on web element lb_page_title
        return self.verify.is_present(self.lb_page_title)

    def is_text_lb_page_title(self, text):
        # This is the function to perform verifyElementText on web element lb_page_title
        return self.verify.is_text(self.lb_page_title, text)

    def is_present_div_inventory_list(self):
        # This is the function to perform verifyIsElementPresent on web element div_inventory_list
        return self.verify.is_present(self.div_inventory_list)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

