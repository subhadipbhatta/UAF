from collab.ui.base.base_page_playwright import BasePagePlaywright


class CheckoutCompletePage(BasePagePlaywright):
    lb_lb_thank_you_message = "xpath|//h2[@data-test='complete-header']"
    btn_btn_back_home = "xpath|//button[@data-test='back-to-products']"

    def __init__(self, page):
        super(CheckoutCompletePage, self).__init__(page)

    def get_text_lb_lb_thank_you_message(self):
        # This is the function to perform getText on web element lb_lb_thank_you_message
        return self.do.get_text_first(self.lb_lb_thank_you_message)

    def click_btn_btn_back_home(self):
        # This is the function to perform click on web element btn_btn_back_home
        self.do.click_first(self.btn_btn_back_home)
        return self

    def is_text_lb_lb_thank_you_message(self, text):
        # This is the function to perform verifyElementText on web element lb_lb_thank_you_message
        # Using first locator chaining
        return self.verify.is_text(self.lb_lb_thank_you_message, text)

    def is_present_lb_lb_thank_you_message(self):
        # This is the function to perform verifyIsElementPresent on web element lb_lb_thank_you_message
        # Using first locator chaining
        return self.verify.is_present(self.lb_lb_thank_you_message)

    def is_present_btn_btn_back_home(self):
        # This is the function to perform verifyIsElementPresent on web element btn_btn_back_home
        # Using first locator chaining
        return self.verify.is_present(self.btn_btn_back_home)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

