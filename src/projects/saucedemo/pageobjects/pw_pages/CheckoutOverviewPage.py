from collab.ui.base.base_page_playwright import BasePagePlaywright


class CheckoutOverviewPage(BasePagePlaywright):
    btn_finish_button = "css_selector|[data-test='finish']"
    btn_cancel_button = "css_selector|[data-test='cancel']"
    lb_page_title = "css_selector|span.title"
    lb_item_total = "css_selector|div.summary_subtotal_label"
    lb_tax = "css_selector|div.summary_tax_label"
    lb_total = "css_selector|div.summary_total_label"
    div_payment_info = "css_selector|div.summary_value_label"
    div_cart_item = "css_selector|div.cart_item"

    def __init__(self, page):
        super(CheckoutOverviewPage, self).__init__(page)

    def click_btn_finish_button(self):
        # This is the function to perform click on web element btn_finish_button
        self.do.click(self.btn_finish_button)
        return self

    def get_text_btn_finish_button(self):
        # This is the function to perform getText on web element btn_finish_button
        return self.do.get_text(self.btn_finish_button)

    def get_attribute_btn_finish_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_finish_button
        return self.do.get_attribute(self.btn_finish_button, attribute)

    def click_btn_cancel_button(self):
        # This is the function to perform click on web element btn_cancel_button
        self.do.click(self.btn_cancel_button)
        return self

    def get_text_btn_cancel_button(self):
        # This is the function to perform getText on web element btn_cancel_button
        return self.do.get_text(self.btn_cancel_button)

    def get_attribute_btn_cancel_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_cancel_button
        return self.do.get_attribute(self.btn_cancel_button, attribute)

    def get_text_lb_page_title(self):
        # This is the function to perform getText on web element lb_page_title
        return self.do.get_text(self.lb_page_title)

    def get_text_lb_item_total(self):
        # This is the function to perform getText on web element lb_item_total
        return self.do.get_text(self.lb_item_total)

    def get_text_lb_tax(self):
        # This is the function to perform getText on web element lb_tax
        return self.do.get_text(self.lb_tax)

    def get_text_lb_total(self):
        # This is the function to perform getText on web element lb_total
        return self.do.get_text(self.lb_total)

    def get_text_div_payment_info(self):
        # This is the function to perform getText on web element div_payment_info
        return self.do.get_text(self.div_payment_info)

    def get_attribute_div_payment_info(self, attribute):
        # This is the function to perform getAttribute on web element div_payment_info
        return self.do.get_attribute(self.div_payment_info, attribute)

    def get_text_div_cart_item(self):
        # This is the function to perform getText on web element div_cart_item
        return self.do.get_text(self.div_cart_item)

    def get_attribute_div_cart_item(self, attribute):
        # This is the function to perform getAttribute on web element div_cart_item
        return self.do.get_attribute(self.div_cart_item, attribute)

    def is_present_btn_finish_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_finish_button
        return self.verify.is_present(self.btn_finish_button)

    def is_text_btn_finish_button(self, text):
        # This is the function to perform verifyElementText on web element btn_finish_button
        return self.verify.is_text(self.btn_finish_button, text)

    def is_present_btn_cancel_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_cancel_button
        return self.verify.is_present(self.btn_cancel_button)

    def is_text_btn_cancel_button(self, text):
        # This is the function to perform verifyElementText on web element btn_cancel_button
        return self.verify.is_text(self.btn_cancel_button, text)

    def is_present_lb_page_title(self):
        # This is the function to perform verifyIsElementPresent on web element lb_page_title
        return self.verify.is_present(self.lb_page_title)

    def is_text_lb_page_title(self, text):
        # This is the function to perform verifyElementText on web element lb_page_title
        return self.verify.is_text(self.lb_page_title, text)

    def is_present_lb_item_total(self):
        # This is the function to perform verifyIsElementPresent on web element lb_item_total
        return self.verify.is_present(self.lb_item_total)

    def is_text_lb_item_total(self, text):
        # This is the function to perform verifyElementText on web element lb_item_total
        return self.verify.is_text(self.lb_item_total, text)

    def is_present_lb_tax(self):
        # This is the function to perform verifyIsElementPresent on web element lb_tax
        return self.verify.is_present(self.lb_tax)

    def is_text_lb_tax(self, text):
        # This is the function to perform verifyElementText on web element lb_tax
        return self.verify.is_text(self.lb_tax, text)

    def is_present_lb_total(self):
        # This is the function to perform verifyIsElementPresent on web element lb_total
        return self.verify.is_present(self.lb_total)

    def is_text_lb_total(self, text):
        # This is the function to perform verifyElementText on web element lb_total
        return self.verify.is_text(self.lb_total, text)

    def is_present_div_payment_info(self):
        # This is the function to perform verifyIsElementPresent on web element div_payment_info
        return self.verify.is_present(self.div_payment_info)

    def is_present_div_cart_item(self):
        # This is the function to perform verifyIsElementPresent on web element div_cart_item
        return self.verify.is_present(self.div_cart_item)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

