from collab.ui.base.base_page_playwright import BasePagePlaywright


class ProductsPage(BasePagePlaywright):
    lb_lb_title = "xpath|//*[@data-test='title']"
    btn_btn_add_to_cart_dynamic = "xpath|//button[@data-test='add-to-cart-{}']"
    btn_btn_remove_dynamic = "xpath|//button[@data-test='remove-{}']"
    link_link_cart = "xpath|//a[@data-test='shopping-cart-link']"
    lb_lb_cart_badge = "xpath|//*[@data-test='shopping-cart-badge']"
    ddn_dd_sort = "xpath|//select[@data-test='product-sort-container']"

    def __init__(self, page):
        super(ProductsPage, self).__init__(page)

    def get_text_lb_lb_title(self):
        # This is the function to perform getText on web element lb_lb_title
        return self.do.get_text_first(self.lb_lb_title)

    def click_btn_btn_add_to_cart_dynamic(self, product_key):
        # This is the function to perform click on web element btn_btn_add_to_cart_dynamic
        self.do.click_first(self.btn_btn_add_to_cart_dynamic.format(product_key))
        return self

    def click_btn_btn_remove_dynamic(self, product_key):
        # This is the function to perform click on web element btn_btn_remove_dynamic
        self.do.click_first(self.btn_btn_remove_dynamic.format(product_key))
        return self

    def click_link_link_cart(self):
        # This is the function to perform click on web element link_link_cart
        self.do.click_first(self.link_link_cart)
        return self

    def get_text_lb_lb_cart_badge(self):
        # This is the function to perform getText on web element lb_lb_cart_badge
        return self.do.get_text_first(self.lb_lb_cart_badge)

    def drop_down_select_item_by_text_ddn_dd_sort(self, text):
        # This is the function to perform selectByText on web element ddn_dd_sort
        # Using first locator chaining
        self.do.drop_down_select_item_by_text(self.ddn_dd_sort, text)
        return self

    def is_present_lb_lb_title(self):
        # This is the function to perform verifyIsElementPresent on web element lb_lb_title
        # Using first locator chaining
        return self.verify.is_present(self.lb_lb_title)

    def is_text_lb_lb_title(self, text):
        # This is the function to perform verifyElementText on web element lb_lb_title
        # Using first locator chaining
        return self.verify.is_text(self.lb_lb_title, text)

    def is_present_lb_lb_cart_badge(self):
        # This is the function to perform verifyIsElementPresent on web element lb_lb_cart_badge
        # Using first locator chaining
        return self.verify.is_present(self.lb_lb_cart_badge)

    def is_text_lb_lb_cart_badge(self, text):
        # This is the function to perform verifyElementText on web element lb_lb_cart_badge
        # Using first locator chaining
        return self.verify.is_text(self.lb_lb_cart_badge, text)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

