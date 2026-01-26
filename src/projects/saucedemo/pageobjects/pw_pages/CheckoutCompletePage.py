from collab.ui.base.base_page_playwright import BasePagePlaywright


class CheckoutCompletePage(BasePagePlaywright):
    lb_complete_header = "css_selector|h2.complete-header"
    div_complete_text = "css_selector|div.complete-text"
    btn_back_home_button = "css_selector|[data-test='back-to-products']"
    lb_page_title = "css_selector|span.title"
    img_pony_express_image = "css_selector|img.pony_express"

    def __init__(self, page):
        super(CheckoutCompletePage, self).__init__(page)

    def get_text_lb_complete_header(self):
        # This is the function to perform getText on web element lb_complete_header
        return self.do.get_text(self.lb_complete_header)

    def get_text_div_complete_text(self):
        # This is the function to perform getText on web element div_complete_text
        return self.do.get_text(self.div_complete_text)

    def get_attribute_div_complete_text(self, attribute):
        # This is the function to perform getAttribute on web element div_complete_text
        return self.do.get_attribute(self.div_complete_text, attribute)

    def click_btn_back_home_button(self):
        # This is the function to perform click on web element btn_back_home_button
        self.do.click(self.btn_back_home_button)
        return self

    def get_text_btn_back_home_button(self):
        # This is the function to perform getText on web element btn_back_home_button
        return self.do.get_text(self.btn_back_home_button)

    def get_attribute_btn_back_home_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_back_home_button
        return self.do.get_attribute(self.btn_back_home_button, attribute)

    def get_text_lb_page_title(self):
        # This is the function to perform getText on web element lb_page_title
        return self.do.get_text(self.lb_page_title)

    def get_attribute_img_pony_express_image(self, attribute):
        # This is the function to perform getAttribute on web element img_pony_express_image
        return self.do.get_attribute(self.img_pony_express_image, attribute)

    def is_present_lb_complete_header(self):
        # This is the function to perform verifyIsElementPresent on web element lb_complete_header
        return self.verify.is_present(self.lb_complete_header)

    def is_text_lb_complete_header(self, text):
        # This is the function to perform verifyElementText on web element lb_complete_header
        return self.verify.is_text(self.lb_complete_header, text)

    def is_present_div_complete_text(self):
        # This is the function to perform verifyIsElementPresent on web element div_complete_text
        return self.verify.is_present(self.div_complete_text)

    def is_present_btn_back_home_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_back_home_button
        return self.verify.is_present(self.btn_back_home_button)

    def is_text_btn_back_home_button(self, text):
        # This is the function to perform verifyElementText on web element btn_back_home_button
        return self.verify.is_text(self.btn_back_home_button, text)

    def is_present_lb_page_title(self):
        # This is the function to perform verifyIsElementPresent on web element lb_page_title
        return self.verify.is_present(self.lb_page_title)

    def is_text_lb_page_title(self, text):
        # This is the function to perform verifyElementText on web element lb_page_title
        return self.verify.is_text(self.lb_page_title, text)

    def is_present_img_pony_express_image(self):
        # This is the function to perform verifyIsElementPresent on web element img_pony_express_image
        return self.verify.is_present(self.img_pony_express_image)


    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
    # Add your custom methods below this line. They will be preserved during POM regeneration.
    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====

