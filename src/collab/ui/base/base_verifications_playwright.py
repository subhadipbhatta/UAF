"""
This module contains all common verification methods for Playwright automation.
Methods mirror the Selenium base_verifications.py for consistency.
Uses sync API for all operations.
"""
from playwright.sync_api import Page, TimeoutError as PlaywrightTimeoutError

from collab.core.common.decorators import avoid_exceptions
from collab.core.utils.logger_factory import LoggerFactory
from collab.ui.base.base_locator_playwright import LocatorPlaywright

logger = LoggerFactory.get_logger()


class BaseVerificationsPlaywright:
    """
    Base verifications class for Playwright providing common assertion methods.
    All methods use Playwright's built-in waiting and assertion capabilities.
    """

    def __init__(self, page: Page):
        """
        Initialize BaseVerificationsPlaywright with a Playwright Page object.
        
        Args:
            page (Page): Playwright Page object
        """
        self.page = page
        self.locate = LocatorPlaywright(page)

    def is_text(self, locator_string, expected_value):
        """
        Check if element's text matches the expected value.
        
        Args:
            locator_string (str): Locator in format "type|value"
            expected_value (str): Expected text value
            
        Returns:
            bool: True if text matches, False otherwise
        """
        try:
            locator = self.locate.get_locator(locator_string)
            actual_text = locator.inner_text()
            result = actual_text == expected_value
            logger.debug(f"Text verification: expected='{expected_value}', actual='{actual_text}', result={result}")
            return result
        except Exception as e:
            logger.error(f"Error verifying text: {e}")
            return False

    def is_value(self, locator_string, expected_value):
        """
        Check if element's value attribute matches the expected value.
        
        Args:
            locator_string (str): Locator in format "type|value"
            expected_value (str): Expected value
            
        Returns:
            bool: True if value matches, False otherwise
        """
        try:
            locator = self.locate.get_locator(locator_string)
            actual_value = locator.input_value()
            result = actual_value == expected_value
            logger.debug(f"Value verification: expected='{expected_value}', actual='{actual_value}', result={result}")
            return result
        except Exception as e:
            logger.error(f"Error verifying value: {e}")
            return False

    def is_attribute_value(self, locator_string, attribute_name, expected_value):
        """
        Check if element's attribute matches the expected value.
        
        Args:
            locator_string (str): Locator in format "type|value"
            attribute_name (str): Name of the attribute
            expected_value (str): Expected attribute value
            
        Returns:
            bool: True if attribute value matches, False otherwise
        """
        try:
            locator = self.locate.get_locator(locator_string)
            actual_value = locator.get_attribute(attribute_name)
            result = actual_value == expected_value
            logger.debug(f"Attribute '{attribute_name}' verification: expected='{expected_value}', actual='{actual_value}', result={result}")
            return result
        except Exception as e:
            logger.error(f"Error verifying attribute: {e}")
            return False

    def is_value_of_css_property(self, locator_string, css_property, expected_value):
        """
        Check if element's CSS property matches the expected value.
        
        Args:
            locator_string (str): Locator in format "type|value"
            css_property (str): Name of the CSS property
            expected_value (str): Expected CSS property value
            
        Returns:
            bool: True if CSS property matches, False otherwise
        """
        try:
            locator = self.locate.get_locator(locator_string)
            actual_value = locator.evaluate(f"element => getComputedStyle(element).{css_property}")
            result = actual_value == expected_value
            logger.debug(f"CSS property '{css_property}' verification: expected='{expected_value}', actual='{actual_value}', result={result}")
            return result
        except Exception as e:
            logger.error(f"Error verifying CSS property: {e}")
            return False

    def is_property_value(self, locator_string, property_name, expected_value):
        """
        Check if element's property matches the expected value.
        
        Args:
            locator_string (str): Locator in format "type|value"
            property_name (str): Name of the property
            expected_value (Any): Expected property value
            
        Returns:
            bool: True if property matches, False otherwise
        """
        try:
            locator = self.locate.get_locator(locator_string)
            actual_value = locator.evaluate(f"element => element.{property_name}")
            result = actual_value == expected_value
            logger.debug(f"Property '{property_name}' verification: expected='{expected_value}', actual='{actual_value}', result={result}")
            return result
        except Exception as e:
            logger.error(f"Error verifying property: {e}")
            return False

    def is_displayed(self, locator_string):
        """
        Check if element is visible on the page.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            bool: True if element is visible, False otherwise
        """
        try:
            locator = self.locate.get_locator(locator_string)
            is_visible = locator.is_visible()
            logger.debug(f"Element visible status: {is_visible} for element: {locator_string}")
            return is_visible
        except Exception as e:
            logger.error(f"Error checking if element is displayed: {e}")
            return False

    def is_not_displayed(self, locator_string):
        """
        Check if element is not visible on the page.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            bool: True if element is not visible, False otherwise
        """
        return not self.is_displayed(locator_string)

    @avoid_exceptions(exceptions=PlaywrightTimeoutError, replacement=False)
    def is_present(self, locator_string):
        """
        Check if element is present in the DOM.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            bool: True if element is present, False otherwise
        """
        try:
            locator = self.locate.get_locator(locator_string)
            count = locator.count()
            result = count > 0
            logger.debug(f"Element present status: {result} for element: {locator_string}")
            return result
        except Exception as e:
            logger.error(f"Error checking if element is present: {e}")
            return False

    @avoid_exceptions(exceptions=PlaywrightTimeoutError, replacement=True)
    def is_not_present(self, locator_string):
        """
        Check if element is not present in the DOM.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            bool: True if element is not present, False otherwise
        """
        return not self.is_present(locator_string)

    @avoid_exceptions(exceptions=PlaywrightTimeoutError, replacement=True)
    def is_disappeared(self, locator_string):
        """
        Wait for element to disappear and verify it's not visible.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            bool: True if element disappeared, False otherwise
        """
        try:
            locator = self.locate.get_locator(locator_string)
            # Wait for element to be hidden (with default timeout)
            locator.wait_for(state="hidden", timeout=10000)
            logger.debug(f"Element disappeared: {locator_string}")
            return True
        except PlaywrightTimeoutError:
            logger.debug(f"Element did not disappear within timeout: {locator_string}")
            return False
        except Exception as e:
            logger.error(f"Error checking if element disappeared: {e}")
            return False

    def is_enabled(self, locator_string):
        """
        Check if element is enabled.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            bool: True if element is enabled, False otherwise
        """
        try:
            locator = self.locate.get_locator(locator_string)
            is_enabled = locator.is_enabled()
            logger.debug(f"Element enabled status: {is_enabled} for element: {locator_string}")
            return is_enabled
        except Exception as e:
            logger.error(f"Error checking if element is enabled: {e}")
            return False

    def is_not_enabled(self, locator_string):
        """
        Check if element is not enabled (disabled).
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            bool: True if element is disabled, False otherwise
        """
        return not self.is_enabled(locator_string)

    def are_dropdown_values(self, locator_string, drop_down_values):
        """
        Check if all specified values are present in dropdown's selected options.
        
        Args:
            locator_string (str): Locator in format "type|value"
            drop_down_values (list): List of expected values
            
        Returns:
            bool: True if all values are present, False otherwise
        """
        try:
            locator = self.locate.get_locator(locator_string)
            actual_values = locator.evaluate("""
                element => Array.from(element.selectedOptions).map(option => option.value)
            """)
            
            for item in drop_down_values:
                if item not in actual_values:
                    logger.debug(f"Value '{item}' not found in dropdown selected options")
                    return False
            
            logger.debug(f"All dropdown values verified: {drop_down_values}")
            return True
        except Exception as e:
            logger.error(f"Error verifying dropdown values: {e}")
            return False

    def are_dropdown_texts(self, locator_string, drop_down_texts):
        """
        Check if all specified texts are present in dropdown's selected options.
        
        Args:
            locator_string (str): Locator in format "type|value"
            drop_down_texts (list): List of expected texts
            
        Returns:
            bool: True if all texts are present, False otherwise
        """
        try:
            locator = self.locate.get_locator(locator_string)
            actual_texts = locator.evaluate("""
                element => Array.from(element.selectedOptions).map(option => option.text)
            """)
            
            for item in drop_down_texts:
                if item not in actual_texts:
                    logger.debug(f"Text '{item}' not found in dropdown selected options")
                    return False
            
            logger.debug(f"All dropdown texts verified: {drop_down_texts}")
            return True
        except Exception as e:
            logger.error(f"Error verifying dropdown texts: {e}")
            return False

    def is_dropdown_contains_value(self, locator_string, expected_value):
        """
        Check if dropdown's selected options contain the specified value.
        
        Args:
            locator_string (str): Locator in format "type|value"
            expected_value (str): Expected value
            
        Returns:
            bool: True if value is present, False otherwise
        """
        try:
            locator = self.locate.get_locator(locator_string)
            actual_values = locator.evaluate("""
                element => Array.from(element.selectedOptions).map(option => option.value)
            """)
            
            result = expected_value in actual_values
            logger.debug(f"Dropdown contains value '{expected_value}': {result}")
            return result
        except Exception as e:
            logger.error(f"Error checking dropdown value: {e}")
            return False

    def is_dropdown_contains_text(self, locator_string, expected_text):
        """
        Check if dropdown's selected options contain the specified text.
        
        Args:
            locator_string (str): Locator in format "type|value"
            expected_text (str): Expected text
            
        Returns:
            bool: True if text is present, False otherwise
        """
        try:
            locator = self.locate.get_locator(locator_string)
            actual_texts = locator.evaluate("""
                element => Array.from(element.selectedOptions).map(option => option.text)
            """)
            
            result = expected_text in actual_texts
            logger.debug(f"Dropdown contains text '{expected_text}': {result}")
            return result
        except Exception as e:
            logger.error(f"Error checking dropdown text: {e}")
            return False

    # ==================== Extended Verification Methods ====================

    def is_option_selected_text(self, locator_string, text):
        """
        Check if an option with the specified text is selected.
        
        Args:
            locator_string (str): Locator in format "type|value"
            text (str): Expected selected option text
            
        Returns:
            bool: True if option is selected
        """
        try:
            locator = self.locate.get_locator(locator_string)
            selected_text = locator.evaluate("""
                el => {
                    if (el.selectedOptions) {
                        return Array.from(el.selectedOptions).map(opt => opt.text);
                    }
                    // For custom comboboxes, check aria-selected
                    const selected = el.querySelector('[aria-selected="true"]');
                    return selected ? [selected.innerText] : [];
                }
            """)
            result = text in selected_text
            logger.debug(f"Option '{text}' selected: {result}")
            return result
        except Exception as e:
            logger.error(f"Error checking selected option: {e}")
            return False

    def is_options_count(self, locator_string, count):
        """
        Check if the number of options matches the expected count.
        
        Args:
            locator_string (str): Locator in format "type|value"
            count (int): Expected count
            
        Returns:
            bool: True if count matches
        """
        try:
            locator = self.locate.get_locator(locator_string)
            actual_count = locator.evaluate("""
                el => el.options ? el.options.length : el.querySelectorAll('[role=option]').length
            """)
            result = actual_count == int(count)
            logger.debug(f"Options count {actual_count} == {count}: {result}")
            return result
        except Exception as e:
            logger.error(f"Error checking options count: {e}")
            return False

    def is_checked(self, locator_string):
        """
        Check if a checkbox/radio button is checked.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            bool: True if checked
        """
        try:
            locator = self.locate.get_locator(locator_string)
            is_checked = locator.is_checked()
            logger.debug(f"Element checked: {is_checked}")
            return is_checked
        except Exception as e:
            logger.error(f"Error checking if element is checked: {e}")
            return False

    def is_selected(self, locator_string):
        """
        Check if an option/tab/tree item is selected.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            bool: True if selected
        """
        try:
            locator = self.locate.get_locator(locator_string)
            is_selected = locator.evaluate("""
                el => el.selected || el.getAttribute('aria-selected') === 'true' || 
                      el.classList.contains('selected') || el.classList.contains('slds-is-active')
            """)
            logger.debug(f"Element selected: {is_selected}")
            return is_selected
        except Exception as e:
            logger.error(f"Error checking if element is selected: {e}")
            return False

    def is_visible(self, locator_string):
        """
        Check if an element is visible.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            bool: True if visible
        """
        try:
            locator = self.locate.get_locator(locator_string)
            is_visible = locator.is_visible()
            logger.debug(f"Element visible: {is_visible}")
            return is_visible
        except Exception as e:
            logger.error(f"Error checking visibility: {e}")
            return False

    def is_hidden(self, locator_string):
        """
        Check if an element is hidden.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            bool: True if hidden
        """
        try:
            locator = self.locate.get_locator(locator_string)
            is_hidden = not locator.is_visible()
            logger.debug(f"Element hidden: {is_hidden}")
            return is_hidden
        except Exception as e:
            logger.error(f"Error checking if hidden: {e}")
            return True

    def is_dialog_open(self, locator_string):
        """
        Check if a dialog is currently open.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            bool: True if dialog is open
        """
        try:
            locator = self.locate.get_locator(locator_string)
            is_open = locator.is_visible()
            logger.debug(f"Dialog open: {is_open}")
            return is_open
        except Exception as e:
            logger.error(f"Error checking dialog state: {e}")
            return False

    def is_row_count(self, locator_string, count):
        """
        Check if the number of rows in a grid matches the expected count.
        
        Args:
            locator_string (str): Locator in format "type|value"
            count (int): Expected row count
            
        Returns:
            bool: True if count matches
        """
        try:
            locator = self.locate.get_locator(locator_string)
            actual_count = locator.evaluate("""
                el => {
                    const rows = el.querySelectorAll('tr, [role=row]');
                    return rows.length > 0 ? rows.length - 1 : 0;
                }
            """)
            result = actual_count == int(count)
            logger.debug(f"Row count {actual_count} == {count}: {result}")
            return result
        except Exception as e:
            logger.error(f"Error checking row count: {e}")
            return False

    def is_expanded(self, locator_string):
        """
        Check if a tree item or collapsible element is expanded.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            bool: True if expanded
        """
        try:
            locator = self.locate.get_locator(locator_string)
            is_expanded = locator.evaluate("el => el.getAttribute('aria-expanded') === 'true'")
            logger.debug(f"Element expanded: {is_expanded}")
            return is_expanded
        except Exception as e:
            logger.error(f"Error checking expanded state: {e}")
            return False
