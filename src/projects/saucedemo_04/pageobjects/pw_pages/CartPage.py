from collab.ui.base.base_page_playwright import BasePagePlaywright


class CartPage(BasePagePlaywright):
    lb_lb_title = "xpath|//*[@data-test='title']"
    lb_lb_cart_badge = "xpath|//*[@data-test='shopping-cart-badge']"
    btn_btn_remove_bike_light = "xpath|//*[@data-test='remove-sauce-labs-bike-light']"
    btn_btn_continue_shopping = "xpath|//*[@data-test='continue-shopping']"
    btn_btn_checkout = "xpath|//*[@data-test='checkout']"
    div_div_cart_item_names = "xpath|//*[@data-test='inventory-item-name']"
    div_div_cart_item_prices = "xpath|//*[@data-test='inventory-item-price']"
    div_div_cart_items = "xpath|//*[@data-test='inventory-item']"

    def __init__(self, page):
        super(CartPage, self).__init__(page)

    def get_text_lb_lb_title(self):
        # This is the function to perform getText on web element lb_lb_title
        return self.do.get_text_first(self.lb_lb_title)

    def get_text_lb_lb_cart_badge(self):
        # This is the function to perform getText on web element lb_lb_cart_badge
        return self.do.get_text_first(self.lb_lb_cart_badge)

    def click_btn_btn_remove_bike_light(self):
        # This is the function to perform click on web element btn_btn_remove_bike_light
        self.do.click_first(self.btn_btn_remove_bike_light)
        return self

    def click_btn_btn_continue_shopping(self):
        # This is the function to perform click on web element btn_btn_continue_shopping
        self.do.click_first(self.btn_btn_continue_shopping)
        return self

    def click_btn_btn_checkout(self):
        # This is the function to perform click on web element btn_btn_checkout
        self.do.click_first(self.btn_btn_checkout)
        return self

    def get_text_div_div_cart_item_names(self):
        # This is the function to perform getText on web element div_div_cart_item_names
        # Using all locator chaining - returns list of texts
        locator = self.locate.get_locator(self.div_div_cart_item_names)
        return locator.all_inner_texts()

    def get_text_div_div_cart_item_prices(self):
        # This is the function to perform getText on web element div_div_cart_item_prices
        # Using all locator chaining - returns list of texts
        locator = self.locate.get_locator(self.div_div_cart_item_prices)
        return locator.all_inner_texts()

    def get_text_div_div_cart_items(self):
        # This is the function to perform getText on web element div_div_cart_items
        # Using all locator chaining - returns list of texts
        locator = self.locate.get_locator(self.div_div_cart_items)
        return locator.all_inner_texts()

    def is_text_lb_lb_title(self, text):
        # This is the function to perform verifyElementText on web element lb_lb_title
        # Using first locator chaining
        return self.verify.is_text(self.lb_lb_title, text)

    def is_text_lb_lb_cart_badge(self, text):
        # This is the function to perform verifyElementText on web element lb_lb_cart_badge
        # Using first locator chaining
        return self.verify.is_text(self.lb_lb_cart_badge, text)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

