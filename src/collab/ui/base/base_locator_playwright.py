"""
This module contains locator functionality for Playwright automation.
It parses locator strings and returns Playwright Locator objects.
"""
from playwright.sync_api import Page, Locator as PlaywrightLocator

from collab.core.utils.logger_factory import LoggerFactory
from collab.ui.constants.ui_constants import Generic

logger = LoggerFactory.get_logger()


class LocatorPlaywright:
    """
    Locator handler for Playwright that converts string locators to Playwright Locator objects.
    Supports various selector strategies including CSS, XPath, text, role, and more.
    Works with sync API.
    """

    def __init__(self, page: Page):
        """
        Initialize the LocatorPlaywright with a Playwright Page object.

        Args:
            page (Page): Playwright Page object
        """
        self.page = page

    def get_locator(self, locator_string: str) -> PlaywrightLocator:
        """
        Parse locator string and return a Playwright Locator object.
        
        Locator string format: "type|value"
        Supported types:
        - id: Element ID (converted to CSS selector)
        - css_selector: CSS selector
        - xpath: XPath expression
        - text: Text content (exact match)
        - role: ARIA role selector
        - data-testid: Data-testid attribute
        - name: Name attribute (converted to CSS selector)
        - class_name: Class name (converted to CSS selector)
        - tag_name: Tag name (converted to CSS selector)
        - shadow: Shadow DOM piercing selector (format: "host >> element")
        - pierce: CSS piercing selector for shadow DOM
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            PlaywrightLocator: Playwright Locator object
            
        Raises:
            Exception: If locator format is invalid
        """
        separator = Generic.LOCATOR_BY_VALUE_SEPARATOR
        
        if separator not in locator_string:
            raise Exception(f"Invalid locator string format: {locator_string}. Expected format: 'type|value'")
        
        locator_type, locator_value = locator_string.split(separator, 1)
        locator_type = locator_type.lower().strip()
        locator_value = locator_value.strip()
        
        logger.debug(f"Parsing locator: type={locator_type}, value={locator_value}")
        
        # Map locator types to Playwright selectors
        if locator_type == "id":
            # Convert ID to CSS selector
            return self.page.locator(f"#{locator_value}")
            
        elif locator_type == "css_selector" or locator_type == "css":
            return self.page.locator(locator_value)
            
        elif locator_type == "xpath":
            return self.page.locator(f"xpath={locator_value}")
            
        elif locator_type == "text":
            # Text content selector
            return self.page.locator(f"text={locator_value}")
            
        elif locator_type == "role":
            # ARIA role selector
            # Format can be: "button" or "button[name='Login']"
            return self.page.locator(f"role={locator_value}")
            
        elif locator_type == "data-testid" or locator_type == "testid":
            # Data-testid attribute
            return self.page.locator(f"[data-testid='{locator_value}']")
            
        elif locator_type == "name":
            # Convert name to CSS selector
            return self.page.locator(f"[name='{locator_value}']")
            
        elif locator_type == "class_name":
            # Convert class name to CSS selector
            return self.page.locator(f".{locator_value}")
            
        elif locator_type == "tag_name":
            # Convert tag name to CSS selector
            return self.page.locator(locator_value)
            
        elif locator_type == "link_text":
            # Exact link text
            return self.page.locator(f"a:has-text('{locator_value}')")
            
        elif locator_type == "partial_link_text":
            # Partial link text
            return self.page.locator(f"a:text-matches('{locator_value}', 'i')")
            
        elif locator_type == "shadow" or locator_type == "pierce":
            # Shadow DOM piercing selector
            # Format: "shadowHost >> shadowElement" or CSS piercing syntax
            # Playwright automatically handles shadow DOM with >> syntax
            return self.page.locator(locator_value)
            
        else:
            raise Exception(f"Invalid locator type: {locator_type}")

    def get_locators(self, locator_string: str):
        """
        Get multiple elements matching the locator.
        Returns the same Locator object which can be used to interact with all matching elements.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            PlaywrightLocator: Playwright Locator object that matches multiple elements
        """
        # In Playwright, a single Locator can match multiple elements
        return self.get_locator(locator_string)

    def get_element_count(self, locator_string: str) -> int:
        """
        Get the count of elements matching the locator.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            int: Number of matching elements
        """
        locator = self.get_locator(locator_string)
        return locator.count()

    def get_nth_element(self, locator_string: str, index: int) -> PlaywrightLocator:
        """
        Get the nth element matching the locator (0-indexed).
        
        Args:
            locator_string (str): Locator in format "type|value"
            index (int): Zero-based index of the element
            
        Returns:
            PlaywrightLocator: Playwright Locator for the nth element
        """
        locator = self.get_locator(locator_string)
        return locator.nth(index)

    def get_locator_with_chain(self, locator_string: str, chain: str = None, chain_index: int = None) -> PlaywrightLocator:
        """
        Get a locator with optional chaining applied (.first, .last, .nth).
        
        Args:
            locator_string (str): Locator in format "type|value"
            chain (str): Chain type - "first", "last", or "nth" (optional)
            chain_index (int): Index for nth chaining (required if chain="nth")
            
        Returns:
            PlaywrightLocator: Playwright Locator with chaining applied
            
        Examples:
            get_locator_with_chain("role|button", chain="first") -> returns .first
            get_locator_with_chain("role|button", chain="nth", chain_index=2) -> returns .nth(2)
        """
        locator = self.get_locator(locator_string)
        
        if chain == "first":
            return locator.first
        elif chain == "last":
            return locator.last
        elif chain == "nth":
            if chain_index is None:
                raise ValueError("chain_index is required when chain='nth'")
            return locator.nth(chain_index)
        else:
            # No chaining, return as-is
            return locator
