from collab.ui.base.base_page_playwright import BasePagePlaywright


class CheckoutStep2Page(BasePagePlaywright):
    lb_lb_item_name = "xpath|//*[@data-test='inventory-item-name']"
    lb_lb_item_price = "xpath|//*[@data-test='inventory-item-price']"
    lb_lb_subtotal = "xpath|//*[@data-test='subtotal-label']"
    lb_lb_tax = "xpath|//*[@data-test='tax-label']"
    lb_lb_total = "xpath|//*[@data-test='total-label']"
    btn_btn_finish = "xpath|//button[@data-test='finish']"

    def __init__(self, page):
        super(CheckoutStep2Page, self).__init__(page)

    def get_text_lb_lb_item_name(self):
        # This is the function to perform getText on web element lb_lb_item_name
        # Using all locator chaining
        return self.do.get_text(self.lb_lb_item_name)

    def get_text_lb_lb_item_price(self):
        # This is the function to perform getText on web element lb_lb_item_price
        # Using all locator chaining
        return self.do.get_text(self.lb_lb_item_price)

    def get_text_lb_lb_subtotal(self):
        # This is the function to perform getText on web element lb_lb_subtotal
        return self.do.get_text_first(self.lb_lb_subtotal)

    def get_text_lb_lb_tax(self):
        # This is the function to perform getText on web element lb_lb_tax
        return self.do.get_text_first(self.lb_lb_tax)

    def get_text_lb_lb_total(self):
        # This is the function to perform getText on web element lb_lb_total
        return self.do.get_text_first(self.lb_lb_total)

    def click_btn_btn_finish(self):
        # This is the function to perform click on web element btn_btn_finish
        self.do.click_first(self.btn_btn_finish)
        return self

    def is_present_lb_lb_item_name(self):
        # This is the function to perform verifyIsElementPresent on web element lb_lb_item_name
        # Using all locator chaining
        return self.verify.is_present(self.lb_lb_item_name)

    def is_text_lb_lb_item_name(self, text):
        # This is the function to perform verifyElementText on web element lb_lb_item_name
        # Using all locator chaining
        return self.verify.is_text(self.lb_lb_item_name, text)

    def is_present_lb_lb_item_price(self):
        # This is the function to perform verifyIsElementPresent on web element lb_lb_item_price
        # Using all locator chaining
        return self.verify.is_present(self.lb_lb_item_price)

    def is_present_lb_lb_subtotal(self):
        # This is the function to perform verifyIsElementPresent on web element lb_lb_subtotal
        # Using first locator chaining
        return self.verify.is_present(self.lb_lb_subtotal)

    def is_text_lb_lb_subtotal(self, text):
        # This is the function to perform verifyElementText on web element lb_lb_subtotal
        # Using first locator chaining
        return self.verify.is_text(self.lb_lb_subtotal, text)

    def is_present_lb_lb_tax(self):
        # This is the function to perform verifyIsElementPresent on web element lb_lb_tax
        # Using first locator chaining
        return self.verify.is_present(self.lb_lb_tax)

    def is_present_lb_lb_total(self):
        # This is the function to perform verifyIsElementPresent on web element lb_lb_total
        # Using first locator chaining
        return self.verify.is_present(self.lb_lb_total)

    def is_text_lb_lb_total(self, text):
        # This is the function to perform verifyElementText on web element lb_lb_total
        # Using first locator chaining
        return self.verify.is_text(self.lb_lb_total, text)

    def is_present_btn_btn_finish(self):
        # This is the function to perform verifyIsElementPresent on web element btn_btn_finish
        # Using first locator chaining
        return self.verify.is_present(self.btn_btn_finish)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

