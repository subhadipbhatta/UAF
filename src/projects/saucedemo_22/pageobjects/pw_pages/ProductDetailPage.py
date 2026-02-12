from collab.ui.base.base_page_playwright import BasePagePlaywright


class ProductDetailPage(BasePagePlaywright):
    lb_lb_product_name = "xpath|//*[@data-test='inventory-item-name']"
    lb_lb_product_desc = "xpath|//*[@data-test='inventory-item-desc']"
    lb_lb_product_price = "xpath|//*[@data-test='inventory-item-price']"
    btn_btn_add_to_cart = "xpath|//button[@data-test='add-to-cart']"
    btn_btn_remove = "xpath|//button[@data-test='remove']"
    btn_btn_back_to_products = "xpath|//button[@data-test='back-to-products']"
    lb_lb_cart_badge = "xpath|//*[@data-test='shopping-cart-badge']"

    def __init__(self, page):
        super(ProductDetailPage, self).__init__(page)

    def get_text_lb_lb_product_name(self):
        # This is the function to perform getText on web element lb_lb_product_name
        return self.do.get_text_first(self.lb_lb_product_name)

    def get_text_lb_lb_product_desc(self):
        # This is the function to perform getText on web element lb_lb_product_desc
        return self.do.get_text_first(self.lb_lb_product_desc)

    def get_text_lb_lb_product_price(self):
        # This is the function to perform getText on web element lb_lb_product_price
        return self.do.get_text_first(self.lb_lb_product_price)

    def click_btn_btn_add_to_cart(self):
        # This is the function to perform click on web element btn_btn_add_to_cart
        self.do.click_first(self.btn_btn_add_to_cart)
        return self

    def click_btn_btn_remove(self):
        # This is the function to perform click on web element btn_btn_remove
        self.do.click_first(self.btn_btn_remove)
        return self

    def click_btn_btn_back_to_products(self):
        # This is the function to perform click on web element btn_btn_back_to_products
        self.do.click_first(self.btn_btn_back_to_products)
        return self

    def get_text_lb_lb_cart_badge(self):
        # This is the function to perform getText on web element lb_lb_cart_badge
        return self.do.get_text_first(self.lb_lb_cart_badge)

    def is_present_lb_lb_product_name(self):
        # This is the function to perform verifyIsElementPresent on web element lb_lb_product_name
        # Using first locator chaining
        return self.verify.is_present(self.lb_lb_product_name)

    def is_text_lb_lb_product_name(self, text):
        # This is the function to perform verifyElementText on web element lb_lb_product_name
        # Using first locator chaining
        return self.verify.is_text(self.lb_lb_product_name, text)

    def is_present_lb_lb_product_desc(self):
        # This is the function to perform verifyIsElementPresent on web element lb_lb_product_desc
        # Using first locator chaining
        return self.verify.is_present(self.lb_lb_product_desc)

    def is_present_lb_lb_product_price(self):
        # This is the function to perform verifyIsElementPresent on web element lb_lb_product_price
        # Using first locator chaining
        return self.verify.is_present(self.lb_lb_product_price)

    def is_present_btn_btn_add_to_cart(self):
        # This is the function to perform verifyIsElementPresent on web element btn_btn_add_to_cart
        # Using first locator chaining
        return self.verify.is_present(self.btn_btn_add_to_cart)

    def is_present_btn_btn_remove(self):
        # This is the function to perform verifyIsElementPresent on web element btn_btn_remove
        # Using first locator chaining
        return self.verify.is_present(self.btn_btn_remove)

    def is_present_btn_btn_back_to_products(self):
        # This is the function to perform verifyIsElementPresent on web element btn_btn_back_to_products
        # Using first locator chaining
        return self.verify.is_present(self.btn_btn_back_to_products)

    def is_present_lb_lb_cart_badge(self):
        # This is the function to perform verifyIsElementPresent on web element lb_lb_cart_badge
        # Using first locator chaining
        return self.verify.is_present(self.lb_lb_cart_badge)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

