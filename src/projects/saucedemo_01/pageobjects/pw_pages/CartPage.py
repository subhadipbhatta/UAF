from collab.ui.base.base_page_playwright import BasePagePlaywright


class CartPage(BasePagePlaywright):
    lb_lb_title = "xpath|//*[@data-test='title']"
    lb_lb_cart_badge = "xpath|//*[@data-test='shopping-cart-badge']"
    lb_lb_cart_item_name = "xpath|//*[@data-test='inventory-item-name']"
    lb_lb_cart_item_price = "xpath|//*[@data-test='inventory-item-price']"
    div_div_cart_item = "xpath|//*[@data-test='inventory-item']"
    btn_btn_remove_backpack = "xpath|//button[@data-test='remove-sauce-labs-backpack']"
    btn_btn_remove_bike_light = "xpath|//button[@data-test='remove-sauce-labs-bike-light']"
    btn_btn_remove_bolt_tshirt = "xpath|//button[@data-test='remove-sauce-labs-bolt-t-shirt']"
    btn_btn_remove_fleece_jacket = "xpath|//button[@data-test='remove-sauce-labs-fleece-jacket']"
    btn_btn_continue_shopping = "xpath|//button[@data-test='continue-shopping']"
    btn_btn_checkout = "xpath|//button[@data-test='checkout']"

    def __init__(self, page):
        super(CartPage, self).__init__(page)

    def get_text_lb_lb_title(self):
        # This is the function to perform getText on web element lb_lb_title
        return self.do.get_text_first(self.lb_lb_title)

    def get_text_lb_lb_cart_badge(self):
        # This is the function to perform getText on web element lb_lb_cart_badge
        return self.do.get_text_first(self.lb_lb_cart_badge)

    def get_text_lb_lb_cart_item_name(self):
        # This is the function to perform getText on web element lb_lb_cart_item_name
        # Using all locator chaining
        return self.do.get_text(self.lb_lb_cart_item_name)

    def get_text_lb_lb_cart_item_price(self):
        # This is the function to perform getText on web element lb_lb_cart_item_price
        # Using all locator chaining
        return self.do.get_text(self.lb_lb_cart_item_price)

    def get_text_div_div_cart_item(self):
        # This is the function to perform getText on web element div_div_cart_item
        # Using all locator chaining
        return self.do.get_text(self.div_div_cart_item)

    def click_btn_btn_remove_backpack(self):
        # This is the function to perform click on web element btn_btn_remove_backpack
        self.do.click_first(self.btn_btn_remove_backpack)
        return self

    def click_btn_btn_remove_bike_light(self):
        # This is the function to perform click on web element btn_btn_remove_bike_light
        self.do.click_first(self.btn_btn_remove_bike_light)
        return self

    def click_btn_btn_remove_bolt_tshirt(self):
        # This is the function to perform click on web element btn_btn_remove_bolt_tshirt
        self.do.click_first(self.btn_btn_remove_bolt_tshirt)
        return self

    def click_btn_btn_remove_fleece_jacket(self):
        # This is the function to perform click on web element btn_btn_remove_fleece_jacket
        self.do.click_first(self.btn_btn_remove_fleece_jacket)
        return self

    def click_btn_btn_continue_shopping(self):
        # This is the function to perform click on web element btn_btn_continue_shopping
        self.do.click_first(self.btn_btn_continue_shopping)
        return self

    def click_btn_btn_checkout(self):
        # This is the function to perform click on web element btn_btn_checkout
        self.do.click_first(self.btn_btn_checkout)
        return self

    def is_text_lb_lb_title(self, text):
        # This is the function to perform verifyElementText on web element lb_lb_title
        # Using first locator chaining
        return self.verify.is_text(self.lb_lb_title, text)

    def is_present_lb_lb_title(self):
        # This is the function to perform verifyIsElementPresent on web element lb_lb_title
        # Using first locator chaining
        return self.verify.is_present(self.lb_lb_title)

    def is_present_lb_lb_cart_badge(self):
        # This is the function to perform verifyIsElementPresent on web element lb_lb_cart_badge
        # Using first locator chaining
        return self.verify.is_present(self.lb_lb_cart_badge)

    def is_present_lb_lb_cart_item_name(self):
        # This is the function to perform verifyIsElementPresent on web element lb_lb_cart_item_name
        # Using all locator chaining
        return self.verify.is_present(self.lb_lb_cart_item_name)

    def is_present_div_div_cart_item(self):
        # This is the function to perform verifyIsElementPresent on web element div_div_cart_item
        # Using all locator chaining
        return self.verify.is_present(self.div_div_cart_item)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

