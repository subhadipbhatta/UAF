from collab.ui.base.base_page_playwright import BasePagePlaywright


class ProductsPage(BasePagePlaywright):
    btn_btn_add_backpack = "xpath|//button[@data-test='add-to-cart-sauce-labs-backpack']"
    btn_btn_add_bike_light = "xpath|//button[@data-test='add-to-cart-sauce-labs-bike-light']"
    link_link_cart = "xpath|//a[@data-test='shopping-cart-link']"
    btn_btn_add_tshirt = "xpath|//button[@data-test='add-to-cart-sauce-labs-bolt-t-shirt']"
    btn_btn_add_fleece_jacket = "xpath|//button[@data-test='add-to-cart-sauce-labs-fleece-jacket']"
    ddn_dd_sort = "xpath|//select[@data-test='product-sort-container']"
    lb_lb_product_name = "xpath|//*[@data-test='inventory-item-name']"
    lb_lb_product_price = "xpath|//*[@data-test='inventory-item-price']"
    lb_lb_cart_badge = "xpath|//*[@data-test='shopping-cart-badge']"
    btn_btn_add_onesie = "xpath|//button[@data-test='add-to-cart-sauce-labs-onesie']"
    link_link_product_name_dynamic = "xpath|//a[@data-test='item-{}-title-link']"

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

    def click_link_link_cart(self):
        # This is the function to perform click on web element link_link_cart
        self.do.click_first(self.link_link_cart)
        return self

    def click_btn_btn_add_tshirt(self):
        # This is the function to perform click on web element btn_btn_add_tshirt
        self.do.click_first(self.btn_btn_add_tshirt)
        return self

    def click_btn_btn_add_fleece_jacket(self):
        # This is the function to perform click on web element btn_btn_add_fleece_jacket
        self.do.click_first(self.btn_btn_add_fleece_jacket)
        return self

    def drop_down_select_item_by_value_ddn_dd_sort(self, value):
        # This is the function to perform selectByValue on web element ddn_dd_sort
        # Using first locator chaining
        self.do.drop_down_select_item_by_value(self.ddn_dd_sort, value)
        return self

    def drop_down_select_item_by_text_ddn_dd_sort(self, text):
        # This is the function to perform selectByText on web element ddn_dd_sort
        # Using first locator chaining
        self.do.drop_down_select_item_by_text(self.ddn_dd_sort, text)
        return self

    def drop_down_get_selected_text_ddn_dd_sort(self):
        # This is the function to perform getSelectedText on web element ddn_dd_sort
        # Using first locator chaining
        return self.do.drop_down_get_selected_text(self.ddn_dd_sort)

    def get_text_lb_lb_product_name(self):
        # This is the function to perform getText on web element lb_lb_product_name
        # Using all locator chaining
        return self.do.get_text(self.lb_lb_product_name)

    def get_text_lb_lb_product_price(self):
        # This is the function to perform getText on web element lb_lb_product_price
        # Using all locator chaining
        return self.do.get_text(self.lb_lb_product_price)

    def get_text_lb_lb_cart_badge(self):
        # This is the function to perform getText on web element lb_lb_cart_badge
        return self.do.get_text_first(self.lb_lb_cart_badge)

    def click_btn_btn_add_onesie(self):
        # This is the function to perform click on web element btn_btn_add_onesie
        self.do.click_first(self.btn_btn_add_onesie)
        return self

    def click_link_link_product_name_dynamic(self, product_id):
        # This is the function to perform click on web element link_link_product_name_dynamic
        self.do.click_first(self.link_link_product_name_dynamic.format(product_id))
        return self

    def is_present_btn_btn_add_backpack(self):
        # This is the function to perform verifyIsElementPresent on web element btn_btn_add_backpack
        # Using first locator chaining
        return self.verify.is_present(self.btn_btn_add_backpack)

    def is_present_btn_btn_add_bike_light(self):
        # This is the function to perform verifyIsElementPresent on web element btn_btn_add_bike_light
        # Using first locator chaining
        return self.verify.is_present(self.btn_btn_add_bike_light)

    def is_present_link_link_cart(self):
        # This is the function to perform verifyIsElementPresent on web element link_link_cart
        # Using first locator chaining
        return self.verify.is_present(self.link_link_cart)

    def is_present_btn_btn_add_tshirt(self):
        # This is the function to perform verifyIsElementPresent on web element btn_btn_add_tshirt
        # Using first locator chaining
        return self.verify.is_present(self.btn_btn_add_tshirt)

    def is_present_btn_btn_add_fleece_jacket(self):
        # This is the function to perform verifyIsElementPresent on web element btn_btn_add_fleece_jacket
        # Using first locator chaining
        return self.verify.is_present(self.btn_btn_add_fleece_jacket)

    def is_present_lb_lb_product_name(self):
        # This is the function to perform verifyIsElementPresent on web element lb_lb_product_name
        # Using all locator chaining
        return self.verify.is_present(self.lb_lb_product_name)

    def is_present_lb_lb_product_price(self):
        # This is the function to perform verifyIsElementPresent on web element lb_lb_product_price
        # Using all locator chaining
        return self.verify.is_present(self.lb_lb_product_price)

    def is_present_lb_lb_cart_badge(self):
        # This is the function to perform verifyIsElementPresent on web element lb_lb_cart_badge
        # Using first locator chaining
        return self.verify.is_present(self.lb_lb_cart_badge)

    def is_present_btn_btn_add_onesie(self):
        # This is the function to perform verifyIsElementPresent on web element btn_btn_add_onesie
        # Using first locator chaining
        return self.verify.is_present(self.btn_btn_add_onesie)

    def is_present_link_link_product_name_dynamic(self, product_id):
        # This is the function to perform verifyIsElementPresent on web element link_link_product_name_dynamic
        # Using first locator chaining
        return self.verify.is_present(self.link_link_product_name_dynamic.format(product_id))


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

