from collab.ui.base.base_page_playwright import BasePagePlaywright


class BookDetailsPage(BasePagePlaywright):
    lb_book_title = "id|title-wrapper"
    lb_book_title_value = "id|userName-value"
    lb_isbn_label = "css_selector|#ISBN-wrapper .text-right"
    lb_isbn_value = "css_selector|#ISBN-wrapper #userName-value"
    lb_author_label = "css_selector|#author-wrapper .text-right"
    lb_author_value = "css_selector|#author-wrapper #userName-value"
    lb_publisher_label = "css_selector|#publisher-wrapper .text-right"
    lb_publisher_value = "css_selector|#publisher-wrapper #userName-value"
    lb_total_pages_label = "css_selector|#pages-wrapper .text-right"
    lb_total_pages_value = "css_selector|#pages-wrapper #userName-value"
    lb_description_label = "css_selector|#description-wrapper .text-right"
    lb_description_value = "css_selector|#description-wrapper #userName-value"
    lb_website_label = "css_selector|#website-wrapper .text-right"
    link_website_value = "css_selector|#website-wrapper #userName-value a"
    img_book_image = "css_selector|#ISBN-wrapper img"
    btn_back_to_book_store_button = "xpath|//button[text()='Back To Book Store']"
    btn_add_to_collection_button = "xpath|//button[text()='Add To Your Collection']"
    btn_login_button = "id|login"

    def __init__(self, page):
        super(BookDetailsPage, self).__init__(page)

    def get_text_lb_book_title(self):
        # This is the function to perform getText on web element lb_book_title
        return self.do.get_text(self.lb_book_title)

    def get_text_lb_book_title_value(self):
        # This is the function to perform getText on web element lb_book_title_value
        return self.do.get_text(self.lb_book_title_value)

    def get_text_lb_isbn_label(self):
        # This is the function to perform getText on web element lb_isbn_label
        return self.do.get_text(self.lb_isbn_label)

    def get_text_lb_isbn_value(self):
        # This is the function to perform getText on web element lb_isbn_value
        return self.do.get_text(self.lb_isbn_value)

    def get_text_lb_author_label(self):
        # This is the function to perform getText on web element lb_author_label
        return self.do.get_text(self.lb_author_label)

    def get_text_lb_author_value(self):
        # This is the function to perform getText on web element lb_author_value
        return self.do.get_text(self.lb_author_value)

    def get_text_lb_publisher_label(self):
        # This is the function to perform getText on web element lb_publisher_label
        return self.do.get_text(self.lb_publisher_label)

    def get_text_lb_publisher_value(self):
        # This is the function to perform getText on web element lb_publisher_value
        return self.do.get_text(self.lb_publisher_value)

    def get_text_lb_total_pages_label(self):
        # This is the function to perform getText on web element lb_total_pages_label
        return self.do.get_text(self.lb_total_pages_label)

    def get_text_lb_total_pages_value(self):
        # This is the function to perform getText on web element lb_total_pages_value
        return self.do.get_text(self.lb_total_pages_value)

    def get_text_lb_description_label(self):
        # This is the function to perform getText on web element lb_description_label
        return self.do.get_text(self.lb_description_label)

    def get_text_lb_description_value(self):
        # This is the function to perform getText on web element lb_description_value
        return self.do.get_text(self.lb_description_value)

    def get_text_lb_website_label(self):
        # This is the function to perform getText on web element lb_website_label
        return self.do.get_text(self.lb_website_label)

    def click_link_website_value(self):
        # This is the function to perform click on web element link_website_value
        self.do.click(self.link_website_value)
        return self

    def get_text_link_website_value(self):
        # This is the function to perform getText on web element link_website_value
        return self.do.get_text(self.link_website_value)

    def get_attribute_img_book_image(self, attribute):
        # This is the function to perform getAttribute on web element img_book_image
        return self.do.get_attribute(self.img_book_image, attribute)

    def click_btn_back_to_book_store_button(self):
        # This is the function to perform click on web element btn_back_to_book_store_button
        self.do.click(self.btn_back_to_book_store_button)
        return self

    def get_text_btn_back_to_book_store_button(self):
        # This is the function to perform getText on web element btn_back_to_book_store_button
        return self.do.get_text(self.btn_back_to_book_store_button)

    def get_attribute_btn_back_to_book_store_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_back_to_book_store_button
        return self.do.get_attribute(self.btn_back_to_book_store_button, attribute)

    def click_btn_add_to_collection_button(self):
        # This is the function to perform click on web element btn_add_to_collection_button
        self.do.click(self.btn_add_to_collection_button)
        return self

    def get_text_btn_add_to_collection_button(self):
        # This is the function to perform getText on web element btn_add_to_collection_button
        return self.do.get_text(self.btn_add_to_collection_button)

    def get_attribute_btn_add_to_collection_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_add_to_collection_button
        return self.do.get_attribute(self.btn_add_to_collection_button, attribute)

    def click_btn_login_button(self):
        # This is the function to perform click on web element btn_login_button
        self.do.click(self.btn_login_button)
        return self

    def get_text_btn_login_button(self):
        # This is the function to perform getText on web element btn_login_button
        return self.do.get_text(self.btn_login_button)

    def get_attribute_btn_login_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_login_button
        return self.do.get_attribute(self.btn_login_button, attribute)

    def is_present_lb_book_title(self):
        # This is the function to perform verifyIsElementPresent on web element lb_book_title
        return self.verify.is_present(self.lb_book_title)

    def is_text_lb_book_title(self, text):
        # This is the function to perform verifyElementText on web element lb_book_title
        return self.verify.is_text(self.lb_book_title, text)

    def is_present_lb_book_title_value(self):
        # This is the function to perform verifyIsElementPresent on web element lb_book_title_value
        return self.verify.is_present(self.lb_book_title_value)

    def is_text_lb_book_title_value(self, text):
        # This is the function to perform verifyElementText on web element lb_book_title_value
        return self.verify.is_text(self.lb_book_title_value, text)

    def is_present_lb_isbn_label(self):
        # This is the function to perform verifyIsElementPresent on web element lb_isbn_label
        return self.verify.is_present(self.lb_isbn_label)

    def is_text_lb_isbn_label(self, text):
        # This is the function to perform verifyElementText on web element lb_isbn_label
        return self.verify.is_text(self.lb_isbn_label, text)

    def is_present_lb_isbn_value(self):
        # This is the function to perform verifyIsElementPresent on web element lb_isbn_value
        return self.verify.is_present(self.lb_isbn_value)

    def is_text_lb_isbn_value(self, text):
        # This is the function to perform verifyElementText on web element lb_isbn_value
        return self.verify.is_text(self.lb_isbn_value, text)

    def is_present_lb_author_label(self):
        # This is the function to perform verifyIsElementPresent on web element lb_author_label
        return self.verify.is_present(self.lb_author_label)

    def is_text_lb_author_label(self, text):
        # This is the function to perform verifyElementText on web element lb_author_label
        return self.verify.is_text(self.lb_author_label, text)

    def is_present_lb_author_value(self):
        # This is the function to perform verifyIsElementPresent on web element lb_author_value
        return self.verify.is_present(self.lb_author_value)

    def is_text_lb_author_value(self, text):
        # This is the function to perform verifyElementText on web element lb_author_value
        return self.verify.is_text(self.lb_author_value, text)

    def is_present_lb_publisher_label(self):
        # This is the function to perform verifyIsElementPresent on web element lb_publisher_label
        return self.verify.is_present(self.lb_publisher_label)

    def is_text_lb_publisher_label(self, text):
        # This is the function to perform verifyElementText on web element lb_publisher_label
        return self.verify.is_text(self.lb_publisher_label, text)

    def is_present_lb_publisher_value(self):
        # This is the function to perform verifyIsElementPresent on web element lb_publisher_value
        return self.verify.is_present(self.lb_publisher_value)

    def is_text_lb_publisher_value(self, text):
        # This is the function to perform verifyElementText on web element lb_publisher_value
        return self.verify.is_text(self.lb_publisher_value, text)

    def is_present_lb_total_pages_label(self):
        # This is the function to perform verifyIsElementPresent on web element lb_total_pages_label
        return self.verify.is_present(self.lb_total_pages_label)

    def is_text_lb_total_pages_label(self, text):
        # This is the function to perform verifyElementText on web element lb_total_pages_label
        return self.verify.is_text(self.lb_total_pages_label, text)

    def is_present_lb_total_pages_value(self):
        # This is the function to perform verifyIsElementPresent on web element lb_total_pages_value
        return self.verify.is_present(self.lb_total_pages_value)

    def is_text_lb_total_pages_value(self, text):
        # This is the function to perform verifyElementText on web element lb_total_pages_value
        return self.verify.is_text(self.lb_total_pages_value, text)

    def is_present_lb_description_label(self):
        # This is the function to perform verifyIsElementPresent on web element lb_description_label
        return self.verify.is_present(self.lb_description_label)

    def is_text_lb_description_label(self, text):
        # This is the function to perform verifyElementText on web element lb_description_label
        return self.verify.is_text(self.lb_description_label, text)

    def is_present_lb_description_value(self):
        # This is the function to perform verifyIsElementPresent on web element lb_description_value
        return self.verify.is_present(self.lb_description_value)

    def is_text_lb_description_value(self, text):
        # This is the function to perform verifyElementText on web element lb_description_value
        return self.verify.is_text(self.lb_description_value, text)

    def is_present_lb_website_label(self):
        # This is the function to perform verifyIsElementPresent on web element lb_website_label
        return self.verify.is_present(self.lb_website_label)

    def is_text_lb_website_label(self, text):
        # This is the function to perform verifyElementText on web element lb_website_label
        return self.verify.is_text(self.lb_website_label, text)

    def is_present_link_website_value(self):
        # This is the function to perform verifyIsElementPresent on web element link_website_value
        return self.verify.is_present(self.link_website_value)

    def is_text_link_website_value(self, text):
        # This is the function to perform verifyElementText on web element link_website_value
        return self.verify.is_text(self.link_website_value, text)

    def is_present_img_book_image(self):
        # This is the function to perform verifyIsElementPresent on web element img_book_image
        return self.verify.is_present(self.img_book_image)

    def is_present_btn_back_to_book_store_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_back_to_book_store_button
        return self.verify.is_present(self.btn_back_to_book_store_button)

    def is_text_btn_back_to_book_store_button(self, text):
        # This is the function to perform verifyElementText on web element btn_back_to_book_store_button
        return self.verify.is_text(self.btn_back_to_book_store_button, text)

    def is_present_btn_add_to_collection_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_add_to_collection_button
        return self.verify.is_present(self.btn_add_to_collection_button)

    def is_text_btn_add_to_collection_button(self, text):
        # This is the function to perform verifyElementText on web element btn_add_to_collection_button
        return self.verify.is_text(self.btn_add_to_collection_button, text)

    def is_present_btn_login_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_login_button
        return self.verify.is_present(self.btn_login_button)

    def is_text_btn_login_button(self, text):
        # This is the function to perform verifyElementText on web element btn_login_button
        return self.verify.is_text(self.btn_login_button, text)


