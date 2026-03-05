from collab.ui.base.base_page_playwright import BasePagePlaywright


class CartPage(BasePagePlaywright):
    lb_lb_item_name = "xpath|//div[@data-test='inventory-item-name']"
    lb_lb_item_price = "xpath|//div[@data-test='inventory-item-price']"
    btn_btn_checkout = "xpath|//button[@data-test='checkout']"

    def __init__(self, page):
        super(CartPage, self).__init__(page)

    def get_text_lb_lb_item_name(self):
        # This is the function to perform getText on web element lb_lb_item_name
        return self.do.get_text_first(self.lb_lb_item_name)

    def get_text_lb_lb_item_price(self):
        # This is the function to perform getText on web element lb_lb_item_price
        return self.do.get_text_first(self.lb_lb_item_price)

    def click_btn_btn_checkout(self):
        # This is the function to perform click on web element btn_btn_checkout
        self.do.click_first(self.btn_btn_checkout)
        return self

    def is_text_lb_lb_item_name(self, text):
        # This is the function to perform verifyElementText on web element lb_lb_item_name
        # Using first locator chaining
        return self.verify.is_text(self.lb_lb_item_name, text)

    def is_present_lb_lb_item_name(self):
        # This is the function to perform verifyIsElementPresent on web element lb_lb_item_name
        # Using first locator chaining
        return self.verify.is_present(self.lb_lb_item_name)

    def is_text_lb_lb_item_price(self, text):
        # This is the function to perform verifyElementText on web element lb_lb_item_price
        # Using first locator chaining
        return self.verify.is_text(self.lb_lb_item_price, text)

    def is_present_lb_lb_item_price(self):
        # This is the function to perform verifyIsElementPresent on web element lb_lb_item_price
        # Using first locator chaining
        return self.verify.is_present(self.lb_lb_item_price)

    def is_present_btn_btn_checkout(self):
        # This is the function to perform verifyIsElementPresent on web element btn_btn_checkout
        # Using first locator chaining
        return self.verify.is_present(self.btn_btn_checkout)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

