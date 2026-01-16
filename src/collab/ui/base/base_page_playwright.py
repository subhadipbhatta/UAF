"""
This module contains base page class for Playwright automation.
It provides base features to each sub page class using Playwright sync API.
"""
from playwright.sync_api import Page

from collab.core.utils.logger_factory import LoggerFactory
from collab.ui.base.base_actions_playwright import BaseActionsPlaywright
from collab.ui.base.base_verifications_playwright import BaseVerificationsPlaywright
from collab.ui.base.base_locator_playwright import LocatorPlaywright

logger = LoggerFactory.get_logger()


class BasePagePlaywright:
    """
    Base page class for Playwright providing common functionality for page objects.
    All page object classes should inherit from this class.
    Uses sync API for all operations.
    """

    def __init__(self, page: Page):
        """
        Initialize BasePagePlaywright with a Playwright Page object.
        
        Args:
            page (Page): Playwright Page object
        """
        self.page = page
        self.locate = LocatorPlaywright(page)
        self.do = BaseActionsPlaywright(page)
        self.verify = BaseVerificationsPlaywright(page)

    def open_url(self, url):
        """
        Navigate to the specified URL and wait for the page to load.
        
        Args:
            url (str): URL to navigate to
            
        Returns:
            self: For method chaining
        """
        logger.info(f"Launching url {url}")
        self.page.goto(url)
        # Wait for page to be fully loaded
        self.page.wait_for_load_state("networkidle")
        logger.debug("Page loaded successfully")
        return self

    def get_title(self):
        """
        Get the title of the current page.
        
        Returns:
            str: Page title
        """
        logger.info("Getting page title")
        title = self.page.title()
        logger.debug(f"Page title: {title}")
        return title

    def get_url(self):
        """
        Get the current page URL.
        
        Returns:
            str: Current URL
        """
        logger.info("Getting current URL")
        url = self.page.url
        logger.debug(f"Current URL: {url}")
        return url

    def switch_to_nth_window(self, nth):
        """
        Switch to the nth browser window/tab.
        
        Args:
            nth (int): 1-based index of the window to switch to
            
        Returns:
            self: For method chaining
        """
        context = self.page.context
        pages = context.pages
        number_of_windows = len(pages)
        
        if nth > number_of_windows or nth < 1:
            logger.error(f"Incorrect window number({nth}) passed, actual number of windows: {number_of_windows}")
            return self
        else:
            logger.info(f"Switching to {nth} window")
            # In Playwright, we need to work with the new page object
            # This is a limitation - the page object itself needs to be reassigned
            # In practice, tests should manage multiple page objects
            target_page = pages[nth - 1]
            target_page.bring_to_front()
            logger.debug(f"Switched to window {nth}")
            return self

    def reload_page(self):
        """
        Reload the current page.
        
        Returns:
            self: For method chaining
        """
        logger.info("Reloading page")
        self.page.reload()
        logger.debug("Page reloaded")
        return self

    def go_back(self):
        """
        Navigate back to the previous page.
        
        Returns:
            self: For method chaining
        """
        logger.info("Navigating back")
        self.page.go_back()
        logger.debug("Navigated back")
        return self

    def go_forward(self):
        """
        Navigate forward to the next page.
        
        Returns:
            self: For method chaining
        """
        logger.info("Navigating forward")
        self.page.go_forward()
        logger.debug("Navigated forward")
        return self

    def take_screenshot(self, file_path):
        """
        Take a screenshot and save it to the specified path.
        
        Args:
            file_path (str): Path where screenshot should be saved
            
        Returns:
            self: For method chaining
        """
        logger.info(f"Taking screenshot: {file_path}")
        self.page.screenshot(path=file_path, full_page=True)
        logger.debug(f"Screenshot saved to: {file_path}")
        return self

    def execute_script(self, script, *args):
        """
        Execute JavaScript on the page.
        
        Args:
            script (str): JavaScript code to execute
            *args: Arguments to pass to the script
            
        Returns:
            Any: Result of the script execution
        """
        logger.debug(f"Executing script: {script}")
        result = self.page.evaluate(script, *args)
        logger.debug(f"Script executed successfully")
        return result

    def wait_for_timeout(self, milliseconds):
        """
        Wait for a specified amount of time.
        
        Args:
            milliseconds (int): Time to wait in milliseconds
            
        Returns:
            self: For method chaining
        """
        logger.debug(f"Waiting for {milliseconds}ms")
        self.page.wait_for_timeout(milliseconds)
        return self

    def get_page_source(self):
        """
        Get the HTML source of the current page.
        
        Returns:
            str: Page HTML source
        """
        logger.debug("Getting page source")
        return self.page.content()

    def close_page(self):
        """
        Close the current page/tab.
        
        Returns:
            None
        """
        logger.info("Closing page")
        self.page.close()
        logger.debug("Page closed")
