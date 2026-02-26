from collab.ui.base.base_page_playwright import BasePagePlaywright


class ProductsPage(BasePagePlaywright):
    lb_lb_title = "xpath|//*[@data-test='title']"
    link_link_cart = "xpath|//a[@data-test='shopping-cart-link']"
    lb_lb_cart_badge = "xpath|//*[@data-test='shopping-cart-badge']"
    btn_btn_add_to_cart_backpack = "xpath|//button[@data-test='add-to-cart-sauce-labs-backpack']"
    btn_btn_add_to_cart_bike_light = "xpath|//button[@data-test='add-to-cart-sauce-labs-bike-light']"
    btn_btn_add_to_cart_bolt_tshirt = "xpath|//button[@data-test='add-to-cart-sauce-labs-bolt-t-shirt']"
    btn_btn_add_to_cart_fleece_jacket = "xpath|//button[@data-test='add-to-cart-sauce-labs-fleece-jacket']"
    btn_btn_remove_backpack = "xpath|//button[@data-test='remove-sauce-labs-backpack']"
    btn_btn_remove_bike_light = "xpath|//button[@data-test='remove-sauce-labs-bike-light']"
    btn_btn_remove_bolt_tshirt = "xpath|//button[@data-test='remove-sauce-labs-bolt-t-shirt']"
    btn_btn_remove_fleece_jacket = "xpath|//button[@data-test='remove-sauce-labs-fleece-jacket']"

    def __init__(self, page):
        super(ProductsPage, self).__init__(page)

    def get_text_lb_lb_title(self):
        # This is the function to perform getText on web element lb_lb_title
        return self.do.get_text_first(self.lb_lb_title)

    def click_link_link_cart(self):
        # This is the function to perform click on web element link_link_cart
        self.do.click_first(self.link_link_cart)
        return self

    def get_text_lb_lb_cart_badge(self):
        # This is the function to perform getText on web element lb_lb_cart_badge
        return self.do.get_text_first(self.lb_lb_cart_badge)

    def click_btn_btn_add_to_cart_backpack(self):
        # This is the function to perform click on web element btn_btn_add_to_cart_backpack
        self.do.click_first(self.btn_btn_add_to_cart_backpack)
        return self

    def click_btn_btn_add_to_cart_bike_light(self):
        # This is the function to perform click on web element btn_btn_add_to_cart_bike_light
        self.do.click_first(self.btn_btn_add_to_cart_bike_light)
        return self

    def click_btn_btn_add_to_cart_bolt_tshirt(self):
        # This is the function to perform click on web element btn_btn_add_to_cart_bolt_tshirt
        self.do.click_first(self.btn_btn_add_to_cart_bolt_tshirt)
        return self

    def click_btn_btn_add_to_cart_fleece_jacket(self):
        # This is the function to perform click on web element btn_btn_add_to_cart_fleece_jacket
        self.do.click_first(self.btn_btn_add_to_cart_fleece_jacket)
        return self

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


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

