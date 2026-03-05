from collab.ui.base.base_page_playwright import BasePagePlaywright


class ProductsPage(BasePagePlaywright):
    btn_btn_add_to_cart_onesie = "xpath|//button[@data-test='add-to-cart-sauce-labs-onesie']"
    link_link_shopping_cart = "xpath|//a[@data-test='shopping-cart-link']"

    def __init__(self, page):
        super(ProductsPage, self).__init__(page)

    def click_btn_btn_add_to_cart_onesie(self):
        # This is the function to perform click on web element btn_btn_add_to_cart_onesie
        self.do.click_first(self.btn_btn_add_to_cart_onesie)
        return self

    def click_link_link_shopping_cart(self):
        # This is the function to perform click on web element link_link_shopping_cart
        self.do.click_first(self.link_link_shopping_cart)
        return self

    def is_present_btn_btn_add_to_cart_onesie(self):
        # This is the function to perform verifyIsElementPresent on web element btn_btn_add_to_cart_onesie
        # Using first locator chaining
        return self.verify.is_present(self.btn_btn_add_to_cart_onesie)

    def is_present_link_link_shopping_cart(self):
        # This is the function to perform verifyIsElementPresent on web element link_link_shopping_cart
        # Using first locator chaining
        return self.verify.is_present(self.link_link_shopping_cart)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

