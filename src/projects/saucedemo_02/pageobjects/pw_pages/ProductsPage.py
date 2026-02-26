from collab.ui.base.base_page_playwright import BasePagePlaywright


class ProductsPage(BasePagePlaywright):
    btn_btn_add_backpack = "xpath|//button[@data-test='add-to-cart-sauce-labs-backpack']"
    btn_btn_add_bike_light = "xpath|//button[@data-test='add-to-cart-sauce-labs-bike-light']"
    btn_btn_add_tshirt = "xpath|//button[@data-test='add-to-cart-sauce-labs-bolt-t-shirt']"
    btn_btn_add_fleece_jacket = "xpath|//button[@data-test='add-to-cart-sauce-labs-fleece-jacket']"
    link_link_cart = "xpath|//a[@data-test='shopping-cart-link']"
    lb_lb_cart_badge = "xpath|//*[@data-test='shopping-cart-badge']"

    def __init__(self, page):
        super(ProductsPage, self).__init__(page)

    def click_btn_btn_add_backpack(self):
        # This is the function to perform click on web element btn_btn_add_backpack
        self.do.click_first(self.btn_btn_add_backpack)
        return self

    def click_btn_btn_add_bike_light(self):
        # This is the function to perform click on web element btn_btn_add_bike_light
        self.do.click_first(self.btn_btn_add_bike_light)
        return self

    def click_btn_btn_add_tshirt(self):
        # This is the function to perform click on web element btn_btn_add_tshirt
        self.do.click_first(self.btn_btn_add_tshirt)
        return self

    def click_btn_btn_add_fleece_jacket(self):
        # This is the function to perform click on web element btn_btn_add_fleece_jacket
        self.do.click_first(self.btn_btn_add_fleece_jacket)
        return self

    def click_link_link_cart(self):
        # This is the function to perform click on web element link_link_cart
        self.do.click_first(self.link_link_cart)
        return self

    def get_text_lb_lb_cart_badge(self):
        # This is the function to perform getText on web element lb_lb_cart_badge
        return self.do.get_text_first(self.lb_lb_cart_badge)

    def is_present_btn_btn_add_backpack(self):
        # This is the function to perform verifyIsElementPresent on web element btn_btn_add_backpack
        # Using first locator chaining
        return self.verify.is_present(self.btn_btn_add_backpack)

    def is_present_btn_btn_add_bike_light(self):
        # This is the function to perform verifyIsElementPresent on web element btn_btn_add_bike_light
        # Using first locator chaining
        return self.verify.is_present(self.btn_btn_add_bike_light)

    def is_present_btn_btn_add_tshirt(self):
        # This is the function to perform verifyIsElementPresent on web element btn_btn_add_tshirt
        # Using first locator chaining
        return self.verify.is_present(self.btn_btn_add_tshirt)

    def is_present_btn_btn_add_fleece_jacket(self):
        # This is the function to perform verifyIsElementPresent on web element btn_btn_add_fleece_jacket
        # Using first locator chaining
        return self.verify.is_present(self.btn_btn_add_fleece_jacket)

    def is_present_link_link_cart(self):
        # This is the function to perform verifyIsElementPresent on web element link_link_cart
        # Using first locator chaining
        return self.verify.is_present(self.link_link_cart)

    def is_present_lb_lb_cart_badge(self):
        # This is the function to perform verifyIsElementPresent on web element lb_lb_cart_badge
        # Using first locator chaining
        return self.verify.is_present(self.lb_lb_cart_badge)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

