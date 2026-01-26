from collab.ui.base.base_page_playwright import BasePagePlaywright


class BookStorePage(BasePagePlaywright):
    tb_search_box = "id|searchBox"
    btn_login_button = "id|login"
    div_books_grid = "css_selector|.ReactTable .rt-table"
    link_first_book_link = "css_selector|.rt-tbody .rt-tr-group:first-child .action-buttons a"
    div_book_title_column_header = "css_selector|.rt-thead .rt-tr .rt-th:nth-child(2)"
    div_author_column_header = "css_selector|.rt-thead .rt-tr .rt-th:nth-child(3)"
    div_publisher_column_header = "css_selector|.rt-thead .rt-tr .rt-th:nth-child(4)"
    div_all_book_rows = "css_selector|.rt-tbody .rt-tr-group"
    ddn_rows_per_page_dropdown = "css_selector|select[aria-label='rows per page']"
    btn_previous_button = "css_selector|button:-soup-contains('Previous')"
    btn_next_button = "css_selector|button:-soup-contains('Next')"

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

    def get_text_div_books_grid(self):
        # This is the function to perform getText on web element div_books_grid
        return self.do.get_text(self.div_books_grid)

    def get_attribute_div_books_grid(self, attribute):
        # This is the function to perform getAttribute on web element div_books_grid
        return self.do.get_attribute(self.div_books_grid, attribute)

    def click_link_first_book_link(self):
        # This is the function to perform click on web element link_first_book_link
        self.do.click(self.link_first_book_link)
        return self

    def get_text_link_first_book_link(self):
        # This is the function to perform getText on web element link_first_book_link
        return self.do.get_text(self.link_first_book_link)

    def get_text_div_book_title_column_header(self):
        # This is the function to perform getText on web element div_book_title_column_header
        return self.do.get_text(self.div_book_title_column_header)

    def get_attribute_div_book_title_column_header(self, attribute):
        # This is the function to perform getAttribute on web element div_book_title_column_header
        return self.do.get_attribute(self.div_book_title_column_header, attribute)

    def get_text_div_author_column_header(self):
        # This is the function to perform getText on web element div_author_column_header
        return self.do.get_text(self.div_author_column_header)

    def get_attribute_div_author_column_header(self, attribute):
        # This is the function to perform getAttribute on web element div_author_column_header
        return self.do.get_attribute(self.div_author_column_header, attribute)

    def get_text_div_publisher_column_header(self):
        # This is the function to perform getText on web element div_publisher_column_header
        return self.do.get_text(self.div_publisher_column_header)

    def get_attribute_div_publisher_column_header(self, attribute):
        # This is the function to perform getAttribute on web element div_publisher_column_header
        return self.do.get_attribute(self.div_publisher_column_header, attribute)

    def get_text_div_all_book_rows(self):
        # This is the function to perform getText on web element div_all_book_rows
        return self.do.get_text(self.div_all_book_rows)

    def get_attribute_div_all_book_rows(self, attribute):
        # This is the function to perform getAttribute on web element div_all_book_rows
        return self.do.get_attribute(self.div_all_book_rows, attribute)

    def drop_down_select_item_by_value_ddn_rows_per_page_dropdown(self, value):
        # This is the function to perform selectByValue on web element ddn_rows_per_page_dropdown
        self.do.drop_down_select_item_by_value(self.ddn_rows_per_page_dropdown, value)
        return self

    def drop_down_select_item_by_text_ddn_rows_per_page_dropdown(self, text):
        # This is the function to perform selectByText on web element ddn_rows_per_page_dropdown
        self.do.drop_down_select_item_by_text(self.ddn_rows_per_page_dropdown, text)
        return self

    def drop_down_get_selected_value_ddn_rows_per_page_dropdown(self):
        # This is the function to perform getSelectedValue on web element ddn_rows_per_page_dropdown
        return self.do.drop_down_get_selected_value(self.ddn_rows_per_page_dropdown)

    def click_btn_previous_button(self):
        # This is the function to perform click on web element btn_previous_button
        self.do.click(self.btn_previous_button)
        return self

    def get_attribute_btn_previous_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_previous_button
        return self.do.get_attribute(self.btn_previous_button, attribute)

    def click_btn_next_button(self):
        # This is the function to perform click on web element btn_next_button
        self.do.click(self.btn_next_button)
        return self

    def get_attribute_btn_next_button(self, attribute):
        # This is the function to perform getAttribute on web element btn_next_button
        return self.do.get_attribute(self.btn_next_button, attribute)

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

    def is_present_div_books_grid(self):
        # This is the function to perform verifyIsElementPresent on web element div_books_grid
        return self.verify.is_present(self.div_books_grid)

    def is_present_link_first_book_link(self):
        # This is the function to perform verifyIsElementPresent on web element link_first_book_link
        return self.verify.is_present(self.link_first_book_link)

    def is_present_div_book_title_column_header(self):
        # This is the function to perform verifyIsElementPresent on web element div_book_title_column_header
        return self.verify.is_present(self.div_book_title_column_header)

    def is_present_div_author_column_header(self):
        # This is the function to perform verifyIsElementPresent on web element div_author_column_header
        return self.verify.is_present(self.div_author_column_header)

    def is_present_div_publisher_column_header(self):
        # This is the function to perform verifyIsElementPresent on web element div_publisher_column_header
        return self.verify.is_present(self.div_publisher_column_header)

    def is_present_div_all_book_rows(self):
        # This is the function to perform verifyIsElementPresent on web element div_all_book_rows
        return self.verify.is_present(self.div_all_book_rows)

    def is_present_ddn_rows_per_page_dropdown(self):
        # This is the function to perform verifyIsElementPresent on web element ddn_rows_per_page_dropdown
        return self.verify.is_present(self.ddn_rows_per_page_dropdown)

    def is_present_btn_previous_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_previous_button
        return self.verify.is_present(self.btn_previous_button)

    def is_present_btn_next_button(self):
        # This is the function to perform verifyIsElementPresent on web element btn_next_button
        return self.verify.is_present(self.btn_next_button)


