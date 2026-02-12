from collab.ui.base.base_page_playwright import BasePagePlaywright


class CartPage(BasePagePlaywright):
    div_div_cart_items = "xpath|//div[@data-test='inventory-item']"
    btn_btn_checkout = "xpath|//button[@data-test='checkout']"
    btn_btn_remove_item_dynamic = "xpath|//button[@data-test='remove-{}']"
    lb_lb_item_price = "xpath|//*[@data-test='inventory-item-price']"
    btn_btn_continue_shopping = "xpath|//button[@data-test='continue-shopping']"
    lb_lb_item_quantity = "xpath|//*[@data-test='item-quantity']"
    lb_lb_item_name = "xpath|//*[@data-test='inventory-item-name']"

    def __init__(self, page):
        super(CartPage, self).__init__(page)

    def get_text_div_div_cart_items(self):
        # This is the function to perform getText on web element div_div_cart_items
        # Using all locator chaining
        return self.do.get_text(self.div_div_cart_items)

    def click_btn_btn_checkout(self):
        # This is the function to perform click on web element btn_btn_checkout
        self.do.click_first(self.btn_btn_checkout)
        return self

    def click_btn_btn_remove_item_dynamic(self, item_slug):
        # This is the function to perform click on web element btn_btn_remove_item_dynamic
        self.do.click_first(self.btn_btn_remove_item_dynamic.format(item_slug))
        return self

    def get_text_lb_lb_item_price(self):
        # This is the function to perform getText on web element lb_lb_item_price
        # Using all locator chaining
        return self.do.get_text(self.lb_lb_item_price)

    def click_btn_btn_continue_shopping(self):
        # This is the function to perform click on web element btn_btn_continue_shopping
        self.do.click_first(self.btn_btn_continue_shopping)
        return self

    def get_text_lb_lb_item_quantity(self):
        # This is the function to perform getText on web element lb_lb_item_quantity
        # Using all locator chaining
        return self.do.get_text(self.lb_lb_item_quantity)

    def get_text_lb_lb_item_name(self):
        # This is the function to perform getText on web element lb_lb_item_name
        # Using all locator chaining
        return self.do.get_text(self.lb_lb_item_name)

    def is_present_div_div_cart_items(self):
        # This is the function to perform verifyIsElementPresent on web element div_div_cart_items
        # Using all locator chaining
        return self.verify.is_present(self.div_div_cart_items)

    def is_present_btn_btn_checkout(self):
        # This is the function to perform verifyIsElementPresent on web element btn_btn_checkout
        # Using first locator chaining
        return self.verify.is_present(self.btn_btn_checkout)

    def is_present_btn_btn_remove_item_dynamic(self, item_slug):
        # This is the function to perform verifyIsElementPresent on web element btn_btn_remove_item_dynamic
        # Using first locator chaining
        return self.verify.is_present(self.btn_btn_remove_item_dynamic.format(item_slug))

    def is_present_lb_lb_item_price(self):
        # This is the function to perform verifyIsElementPresent on web element lb_lb_item_price
        # Using all locator chaining
        return self.verify.is_present(self.lb_lb_item_price)

    def is_present_btn_btn_continue_shopping(self):
        # This is the function to perform verifyIsElementPresent on web element btn_btn_continue_shopping
        # Using first locator chaining
        return self.verify.is_present(self.btn_btn_continue_shopping)

    def is_present_lb_lb_item_quantity(self):
        # This is the function to perform verifyIsElementPresent on web element lb_lb_item_quantity
        # Using all locator chaining
        return self.verify.is_present(self.lb_lb_item_quantity)

    def is_present_lb_lb_item_name(self):
        # This is the function to perform verifyIsElementPresent on web element lb_lb_item_name
        # Using all locator chaining
        return self.verify.is_present(self.lb_lb_item_name)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

