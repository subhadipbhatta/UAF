from collab.ui.base.base_page_playwright import BasePagePlaywright


class CartPage(BasePagePlaywright):
    btn_checkout_button = "css_selector|[data-test='checkout']"
    btn_continue_shopping_button = "css_selector|[data-test='continue-shopping']"
    btn_remove_backpack_button = "css_selector|[data-test='remove-sauce-labs-backpack']"
    btn_remove_bike_light_button = "css_selector|[data-test='remove-sauce-labs-bike-light']"
    div_cart_item = "css_selector|div.cart_item"
    lb_page_title = "css_selector|span.title"
    div_cart_quantity = "css_selector|div.cart_quantity"

    def __init__(self, page):
        super(CartPage, self).__init__(page)

    def click_btn_checkout_button(self):
        # This is the function to perform click on web element btn_checkout_button
        self.do.click(self.btn_checkout_button)
        return self

    def get_text_btn_checkout_button(self):
        # This is the function to perform getText on web element btn_checkout_button
        return self.do.get_text(self.btn_checkout_button)

    def get_attribute_btn_checkout_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_checkout_button
        return self.do.get_attribute(self.btn_checkout_button, attribute)

    def click_btn_continue_shopping_button(self):
        # This is the function to perform click on web element btn_continue_shopping_button
        self.do.click(self.btn_continue_shopping_button)
        return self

    def get_text_btn_continue_shopping_button(self):
        # This is the function to perform getText on web element btn_continue_shopping_button
        return self.do.get_text(self.btn_continue_shopping_button)

    def get_attribute_btn_continue_shopping_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_continue_shopping_button
        return self.do.get_attribute(self.btn_continue_shopping_button, attribute)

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

    def get_text_div_cart_item(self):
        # This is the function to perform getText on web element div_cart_item
        return self.do.get_text(self.div_cart_item)

    def get_attribute_div_cart_item(self, attribute):
        # This is the function to perform getAttribute on web element div_cart_item
        return self.do.get_attribute(self.div_cart_item, attribute)

    def get_text_lb_page_title(self):
        # This is the function to perform getText on web element lb_page_title
        return self.do.get_text(self.lb_page_title)

    def get_text_div_cart_quantity(self):
        # This is the function to perform getText on web element div_cart_quantity
        return self.do.get_text(self.div_cart_quantity)

    def is_present_btn_checkout_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_checkout_button
        return self.verify.is_present(self.btn_checkout_button)

    def is_text_btn_checkout_button(self, text):
        # This is the function to perform verifyElementText on web element btn_checkout_button
        return self.verify.is_text(self.btn_checkout_button, text)

    def is_present_btn_continue_shopping_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_continue_shopping_button
        return self.verify.is_present(self.btn_continue_shopping_button)

    def is_text_btn_continue_shopping_button(self, text):
        # This is the function to perform verifyElementText on web element btn_continue_shopping_button
        return self.verify.is_text(self.btn_continue_shopping_button, text)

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

    def is_present_div_cart_item(self):
        # This is the function to perform verifyIsElementPresent on web element div_cart_item
        return self.verify.is_present(self.div_cart_item)

    def is_present_lb_page_title(self):
        # This is the function to perform verifyIsElementPresent on web element lb_page_title
        return self.verify.is_present(self.lb_page_title)

    def is_text_lb_page_title(self, text):
        # This is the function to perform verifyElementText on web element lb_page_title
        return self.verify.is_text(self.lb_page_title, text)

    def is_present_div_cart_quantity(self):
        # This is the function to perform verifyIsElementPresent on web element div_cart_quantity
        return self.verify.is_present(self.div_cart_quantity)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

