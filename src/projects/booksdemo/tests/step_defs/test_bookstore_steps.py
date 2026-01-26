"""
Step definitions for DemoQA BookStore
Uses generated Page Objects from auto_pom_generator_playwright.py
"""
import pytest
from pytest_bdd import scenarios, given, when, then, parsers

from collab.core.utils.logger_factory import LoggerFactory
from collab.ui.base.base_page_playwright import BasePagePlaywright

# Import Generated Page Objects
from projects.booksdemo.pageobjects.pw_pages.BookStorePage import BookStorePage

# Load scenarios from feature file (path relative from step_defs folder)
scenarios('../../features/bookstore.feature')

logger = LoggerFactory.get_logger("BOOKSTORE_BDD")


# ================================
# PAGE OBJECT FIXTURES
# ================================

@pytest.fixture
def bookstore_page(page):
    """Create BookStorePage page object instance."""
    return BookStorePage(page)


# ================================
# GIVEN Steps
# ================================

@given('the application is running', target_fixture='app_status')
def application_running(logger):
    """Verify the application is running."""
    logger.info("Verifying application is running")
    return True


@given('the user is on the BookStore page')
def navigate_to_bookstore(page, prop, base_page, bookstore_page, logger):
    """Navigate to the BookStore page."""
    base_url = prop.environment.get("urls", "test.baseURI1.bookstore")
    
    logger.info(f"Navigating to: {base_url}")
    page.goto(base_url, wait_until='domcontentloaded', timeout=60000)
    
    # Wait for books grid to be visible
    page.wait_for_selector('.ReactTable .rt-table', state='visible', timeout=60000)
    
    # Verify page loaded using page object
    assert bookstore_page.is_present_div_books_grid(), "BookStore page not loaded correctly"
    logger.info("BookStore page loaded successfully")


# ================================
# THEN Steps
# ================================

@then('the user should see all books displayed in the table')
def verify_all_books_displayed(page, bookstore_page, test_data, logger):
    """Verify all books are displayed in the table."""
    logger.info("Verifying all books are displayed")
    
    # Wait for books grid to be visible and stable
    page.wait_for_selector('.rt-tbody .rt-tr-group', state='visible', timeout=10000)
    page.wait_for_timeout(2000)
    
    # Verify the books grid is present
    assert bookstore_page.is_present_div_books_grid(), "Books grid not found"
    
    # Count book rows
    book_rows = page.locator('.rt-tbody .rt-tr-group').all()
    visible_rows = [row for row in book_rows if row.locator('.rt-td:nth-child(2)').inner_text().strip() != '']
    
    logger.info(f"Found {len(visible_rows)} books in the table")
    test_data['initial_book_count'] = len(visible_rows)
    
    assert len(visible_rows) == 8, f"Expected 8 books, but found {len(visible_rows)}"


# ================================
# WHEN Steps
# ================================

@when(parsers.parse('the user searches for "{search_term}"'))
def search_for_books(page, bookstore_page, search_term, logger):
    """Search for books using the search box."""
    logger.info(f"Searching for: {search_term}")
    
    # Enter search term
    bookstore_page.input_text_tb_search_box(search_term)
    
    # Wait for filtering to complete
    page.wait_for_timeout(1000)


@when('the user clears the search box')
def clear_search(page, bookstore_page, logger):
    """Clear the search box."""
    logger.info("Clearing search box")
    
    # Clear the search box
    bookstore_page.clear_value_tb_search_box()
    
    # Wait for table to refresh
    page.wait_for_timeout(1000)


# ================================
# THEN Steps (continued)
# ================================

@then(parsers.parse('the user should see filtered results containing "{text}"'))
def verify_filtered_results_contain_text(page, text, logger):
    """Verify filtered results contain the specified text."""
    logger.info(f"Verifying results contain: {text}")
    
    # Get all visible book rows
    book_rows = page.locator('.rt-tbody .rt-tr-group').all()
    visible_rows = [row for row in book_rows if row.locator('.rt-td:nth-child(2)').inner_text().strip() != '']
    
    logger.info(f"Found {len(visible_rows)} filtered results")
    
    # Verify at least one result contains the text
    found = False
    for row in visible_rows:
        title = row.locator('.rt-td:nth-child(2)').inner_text()
        if text.lower() in title.lower():
            found = True
            break
    
    assert found, f"No results found containing '{text}'"


@then(parsers.parse('the table should show {count:d} JavaScript books'))
def verify_javascript_book_count(page, count, logger):
    """Verify the number of JavaScript books displayed."""
    logger.info(f"Verifying {count} JavaScript books are displayed")
    
    # Get all visible book rows
    book_rows = page.locator('.rt-tbody .rt-tr-group').all()
    visible_rows = [row for row in book_rows if row.locator('.rt-td:nth-child(2)').inner_text().strip() != '']
    
    actual_count = len(visible_rows)
    logger.info(f"Found {actual_count} JavaScript books")
    
    assert actual_count == count, f"Expected {count} books, but found {actual_count}"


@then(parsers.parse('the user should see all {count:d} books displayed again'))
def verify_all_books_displayed_again(page, bookstore_page, count, test_data, logger):
    """Verify all books are displayed again after clearing search."""
    logger.info(f"Verifying all {count} books are displayed again")
    
    # Wait for table to refresh
    page.wait_for_timeout(2000)
    
    # Count book rows
    book_rows = page.locator('.rt-tbody .rt-tr-group').all()
    visible_rows = [row for row in book_rows if row.locator('.rt-td:nth-child(2)').inner_text().strip() != '']
    
    actual_count = len(visible_rows)
    logger.info(f"Found {actual_count} books after clearing search")
    
    assert actual_count == count, f"Expected {count} books, but found {actual_count}"
