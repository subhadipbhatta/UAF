from collab.ui.base.base_page_playwright import BasePagePlaywright


class BookStorePage(BasePagePlaywright):
    tb_search_box = "id|searchBox"
    btn_login_button = "id|login"
    div_books_table = "css_selector|.ReactTable"
    lb_table_header_image = "css_selector|.rt-th:nth-child(1)"
    lb_table_header_title = "css_selector|.rt-th:nth-child(2)"
    lb_table_header_author = "css_selector|.rt-th:nth-child(3)"
    lb_table_header_publisher = "css_selector|.rt-th:nth-child(4)"
    div_book_rows = "css_selector|.rt-tr-group"
    link_book_title_links = "css_selector|.rt-td a"
    link_first_book_link = "css_selector|.rt-tr-group:first-child .rt-td a"
    btn_pagination_previous = "css_selector|.-previous button"
    btn_pagination_next = "css_selector|.-next button"
    tb_page_jump_input = "css_selector|.-pageJump input"
    ddn_rows_per_page_select = "css_selector|.-pageSizeOptions select"
    lb_main_header = "css_selector|.main-header"
    div_book_store_menu_item = "xpath|//span[text()='Book Store']"

    def __init__(self, page):
        super(BookStorePage, self).__init__(page)

    def input_text_tb_search_box(self, text):
        # This is the function to perform setText on web element tb_search_box
        self.do.input_text(self.tb_search_box, text)
        return self

    def get_value_tb_search_box(self):
        # This is the function to perform getValue on web element tb_search_box
        return self.do.get_value(self.tb_search_box)

    def clear_value_tb_search_box(self):
        # This is the function to perform clearText on web element tb_search_box
        self.do.clear_value(self.tb_search_box)
        return self

    def get_attribute_tb_search_box(self, attribute):
        # This is the function to perform getAttribute on web element tb_search_box
        return self.do.get_attribute(self.tb_search_box, attribute)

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

    def get_text_div_books_table(self):
        # This is the function to perform getText on web element div_books_table
        return self.do.get_text(self.div_books_table)

    def get_attribute_div_books_table(self, attribute):
        # This is the function to perform getAttribute on web element div_books_table
        return self.do.get_attribute(self.div_books_table, attribute)

    def get_text_lb_table_header_image(self):
        # This is the function to perform getText on web element lb_table_header_image
        return self.do.get_text(self.lb_table_header_image)

    def get_text_lb_table_header_title(self):
        # This is the function to perform getText on web element lb_table_header_title
        return self.do.get_text(self.lb_table_header_title)

    def get_text_lb_table_header_author(self):
        # This is the function to perform getText on web element lb_table_header_author
        return self.do.get_text(self.lb_table_header_author)

    def get_text_lb_table_header_publisher(self):
        # This is the function to perform getText on web element lb_table_header_publisher
        return self.do.get_text(self.lb_table_header_publisher)

    def get_text_div_book_rows(self):
        # This is the function to perform getText on web element div_book_rows
        return self.do.get_text(self.div_book_rows)

    def get_attribute_div_book_rows(self, attribute):
        # This is the function to perform getAttribute on web element div_book_rows
        return self.do.get_attribute(self.div_book_rows, attribute)

    def click_link_book_title_links(self):
        # This is the function to perform click on web element link_book_title_links
        self.do.click(self.link_book_title_links)
        return self

    def get_text_link_book_title_links(self):
        # This is the function to perform getText on web element link_book_title_links
        return self.do.get_text(self.link_book_title_links)

    def click_link_first_book_link(self):
        # This is the function to perform click on web element link_first_book_link
        self.do.click(self.link_first_book_link)
        return self

    def get_text_link_first_book_link(self):
        # This is the function to perform getText on web element link_first_book_link
        return self.do.get_text(self.link_first_book_link)

    def click_btn_pagination_previous(self):
        # This is the function to perform click on web element btn_pagination_previous
        self.do.click(self.btn_pagination_previous)
        return self

    def get_text_btn_pagination_previous(self):
        # This is the function to perform getText on web element btn_pagination_previous
        return self.do.get_text(self.btn_pagination_previous)

    def get_attribute_btn_pagination_previous(self, attribute):
        # This is the function to perform getAttribute on web element btn_pagination_previous
        return self.do.get_attribute(self.btn_pagination_previous, attribute)

    def click_btn_pagination_next(self):
        # This is the function to perform click on web element btn_pagination_next
        self.do.click(self.btn_pagination_next)
        return self

    def get_text_btn_pagination_next(self):
        # This is the function to perform getText on web element btn_pagination_next
        return self.do.get_text(self.btn_pagination_next)

    def get_attribute_btn_pagination_next(self, attribute):
        # This is the function to perform getAttribute on web element btn_pagination_next
        return self.do.get_attribute(self.btn_pagination_next, attribute)

    def input_text_tb_page_jump_input(self, text):
        # This is the function to perform setText on web element tb_page_jump_input
        self.do.input_text(self.tb_page_jump_input, text)
        return self

    def get_value_tb_page_jump_input(self):
        # This is the function to perform getValue on web element tb_page_jump_input
        return self.do.get_value(self.tb_page_jump_input)

    def clear_value_tb_page_jump_input(self):
        # This is the function to perform clearText on web element tb_page_jump_input
        self.do.clear_value(self.tb_page_jump_input)
        return self

    def get_attribute_tb_page_jump_input(self, attribute):
        # This is the function to perform getAttribute on web element tb_page_jump_input
        return self.do.get_attribute(self.tb_page_jump_input, attribute)

    def drop_down_select_item_by_value_ddn_rows_per_page_select(self, value):
        # This is the function to perform selectByValue on web element ddn_rows_per_page_select
        self.do.drop_down_select_item_by_value(self.ddn_rows_per_page_select, value)
        return self

    def drop_down_select_item_by_text_ddn_rows_per_page_select(self, text):
        # This is the function to perform selectByText on web element ddn_rows_per_page_select
        self.do.drop_down_select_item_by_text(self.ddn_rows_per_page_select, text)
        return self

    def drop_down_get_selected_value_ddn_rows_per_page_select(self):
        # This is the function to perform getSelectedValue on web element ddn_rows_per_page_select
        return self.do.drop_down_get_selected_value(self.ddn_rows_per_page_select)

    def drop_down_get_selected_text_ddn_rows_per_page_select(self):
        # This is the function to perform getSelectedText on web element ddn_rows_per_page_select
        return self.do.drop_down_get_selected_text(self.ddn_rows_per_page_select)

    def get_text_lb_main_header(self):
        # This is the function to perform getText on web element lb_main_header
        return self.do.get_text(self.lb_main_header)

    def click_div_book_store_menu_item(self):
        # This is the function to perform click on web element div_book_store_menu_item
        self.do.click(self.div_book_store_menu_item)
        return self

    def get_text_div_book_store_menu_item(self):
        # This is the function to perform getText on web element div_book_store_menu_item
        return self.do.get_text(self.div_book_store_menu_item)

    def get_attribute_div_book_store_menu_item(self, attribute):
        # This is the function to perform getAttribute on web element div_book_store_menu_item
        return self.do.get_attribute(self.div_book_store_menu_item, attribute)

    def is_present_tb_search_box(self):
        # This is the function to perform verifyIsElementPresent on web element tb_search_box
        return self.verify.is_present(self.tb_search_box)

    def is_value_tb_search_box(self, value):
        # This is the function to perform verifyElementValue on web element tb_search_box
        return self.verify.is_value(self.tb_search_box, value)

    def is_present_btn_login_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_login_button
        return self.verify.is_present(self.btn_login_button)

    def is_text_btn_login_button(self, text):
        # This is the function to perform verifyElementText on web element btn_login_button
        return self.verify.is_text(self.btn_login_button, text)

    def is_present_div_books_table(self):
        # This is the function to perform verifyIsElementPresent on web element div_books_table
        return self.verify.is_present(self.div_books_table)

    def is_present_lb_table_header_image(self):
        # This is the function to perform verifyIsElementPresent on web element lb_table_header_image
        return self.verify.is_present(self.lb_table_header_image)

    def is_text_lb_table_header_image(self, text):
        # This is the function to perform verifyElementText on web element lb_table_header_image
        return self.verify.is_text(self.lb_table_header_image, text)

    def is_present_lb_table_header_title(self):
        # This is the function to perform verifyIsElementPresent on web element lb_table_header_title
        return self.verify.is_present(self.lb_table_header_title)

    def is_text_lb_table_header_title(self, text):
        # This is the function to perform verifyElementText on web element lb_table_header_title
        return self.verify.is_text(self.lb_table_header_title, text)

    def is_present_lb_table_header_author(self):
        # This is the function to perform verifyIsElementPresent on web element lb_table_header_author
        return self.verify.is_present(self.lb_table_header_author)

    def is_text_lb_table_header_author(self, text):
        # This is the function to perform verifyElementText on web element lb_table_header_author
        return self.verify.is_text(self.lb_table_header_author, text)

    def is_present_lb_table_header_publisher(self):
        # This is the function to perform verifyIsElementPresent on web element lb_table_header_publisher
        return self.verify.is_present(self.lb_table_header_publisher)

    def is_text_lb_table_header_publisher(self, text):
        # This is the function to perform verifyElementText on web element lb_table_header_publisher
        return self.verify.is_text(self.lb_table_header_publisher, text)

    def is_present_div_book_rows(self):
        # This is the function to perform verifyIsElementPresent on web element div_book_rows
        return self.verify.is_present(self.div_book_rows)

    def is_present_link_book_title_links(self):
        # This is the function to perform verifyIsElementPresent on web element link_book_title_links
        return self.verify.is_present(self.link_book_title_links)

    def is_text_link_book_title_links(self, text):
        # This is the function to perform verifyElementText on web element link_book_title_links
        return self.verify.is_text(self.link_book_title_links, text)

    def is_present_link_first_book_link(self):
        # This is the function to perform verifyIsElementPresent on web element link_first_book_link
        return self.verify.is_present(self.link_first_book_link)

    def is_text_link_first_book_link(self, text):
        # This is the function to perform verifyElementText on web element link_first_book_link
        return self.verify.is_text(self.link_first_book_link, text)

    def is_present_btn_pagination_previous(self):
        # This is the function to perform verifyIsElementPresent on web element btn_pagination_previous
        return self.verify.is_present(self.btn_pagination_previous)

    def is_present_btn_pagination_next(self):
        # This is the function to perform verifyIsElementPresent on web element btn_pagination_next
        return self.verify.is_present(self.btn_pagination_next)

    def is_present_tb_page_jump_input(self):
        # This is the function to perform verifyIsElementPresent on web element tb_page_jump_input
        return self.verify.is_present(self.tb_page_jump_input)

    def is_value_tb_page_jump_input(self, value):
        # This is the function to perform verifyElementValue on web element tb_page_jump_input
        return self.verify.is_value(self.tb_page_jump_input, value)

    def is_present_ddn_rows_per_page_select(self):
        # This is the function to perform verifyIsElementPresent on web element ddn_rows_per_page_select
        return self.verify.is_present(self.ddn_rows_per_page_select)

    def is_present_lb_main_header(self):
        # This is the function to perform verifyIsElementPresent on web element lb_main_header
        return self.verify.is_present(self.lb_main_header)

    def is_text_lb_main_header(self, text):
        # This is the function to perform verifyElementText on web element lb_main_header
        return self.verify.is_text(self.lb_main_header, text)

    def is_present_div_book_store_menu_item(self):
        # This is the function to perform verifyIsElementPresent on web element div_book_store_menu_item
        return self.verify.is_present(self.div_book_store_menu_item)


