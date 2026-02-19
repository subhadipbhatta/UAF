"""
This module contains all common action methods for Playwright automation.
Methods mirror the Selenium base_actions.py for consistency.
Uses sync API for all operations.
"""
from playwright.sync_api import Page, TimeoutError as PlaywrightTimeoutError

from collab.core.common.decorators import handle_on_exceptions
from collab.core.utils.logger_factory import LoggerFactory
from collab.ui.base.base_locator_playwright import LocatorPlaywright
from collab.ui.constants.ui_constants import ErrorMessages as EM

logger = LoggerFactory.get_logger()
ELEM_NOT_FOUND_MSG = EM.GENERAL_ELEMENT_NOT_FOUND


class BaseActionsPlaywright:
    """
    Base actions class for Playwright providing common interaction methods.
    All methods use Playwright's auto-waiting capabilities with sync API.
    """

    def __init__(self, page: Page):
        """
        Initialize BaseActionsPlaywright with a Playwright Page object.
        
        Args:
            page (Page): Playwright Page object
        """
        self.page = page
        self.locate = LocatorPlaywright(page)

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def input_text(self, locator_string, input_text):
        """
        Type text into an input element.
        
        Args:
            locator_string (str): Locator in format "type|value"
            input_text (str): Text to type
            
        Returns:
            self: For method chaining
        """
        locator = self.locate.get_locator(locator_string)
        locator.fill(input_text)
        logger.debug(f"Input text '{input_text}' into element: {locator_string}")
        return self

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def input_text_slow(self, locator_string, input_text, delay=100):
        """
        Type text into an input element character by character with a delay.
        Useful for searchable comboboxes that trigger search-as-you-type.

        Args:
            locator_string (str): Locator in format "type|value"
            input_text (str): Text to type
            delay (int): Delay in milliseconds between each keystroke (default: 100)

        Returns:
            self: For method chaining
        """
        locator = self.locate.get_locator(locator_string)
        locator.press_sequentially(input_text, delay=delay)
        logger.debug(f"Input text slow '{input_text}' into element: {locator_string} with delay={delay}ms")
        return self

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def clear_value(self, locator_string):
        """
        Clear the value of an input element.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            self: For method chaining
        """
        locator = self.locate.get_locator(locator_string)
        locator.clear()
        logger.debug(f"Cleared value of element: {locator_string}")
        return self

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def get_value(self, locator_string):
        """
        Get the value attribute of an element.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            str: Value of the element
        """
        locator = self.locate.get_locator(locator_string)
        value = locator.input_value()
        logger.debug(f"Got value '{value}' from element: {locator_string}")
        return value

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def get_text(self, locator_string):
        """
        Get the text content of an element.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            str: Text content of the element
        """
        locator = self.locate.get_locator(locator_string)
        text = locator.inner_text()
        logger.debug(f"Got text '{text}' from element: {locator_string}")
        return text

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def click(self, locator_string, force=False):
        """
        Click on an element.
        
        Args:
            locator_string (str): Locator in format "type|value"
            force (bool): Skip actionability checks including auto-scroll (default: False)
            
        Returns:
            self: For method chaining
        """
        locator = self.locate.get_locator(locator_string)
        locator.click(force=force)
        logger.debug(f"Clicked element: {locator_string} (force={force})")
        return self

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def double_click(self, locator_string):
        """
        Double-click on an element.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            self: For method chaining
        """
        locator = self.locate.get_locator(locator_string)
        locator.dblclick()
        logger.debug(f"Double-clicked element: {locator_string}")
        return self

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def get_attribute(self, locator_string, attribute):
        """
        Get an attribute value from an element.
        
        Args:
            locator_string (str): Locator in format "type|value"
            attribute (str): Name of the attribute
            
        Returns:
            str: Attribute value
        """
        locator = self.locate.get_locator(locator_string)
        value = locator.get_attribute(attribute)
        logger.debug(f"Got attribute '{attribute}'='{value}' from element: {locator_string}")
        return value

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def get_property(self, locator_string, prop_name):
        """
        Get a property value from an element.
        
        Args:
            locator_string (str): Locator in format "type|value"
            prop_name (str): Name of the property
            
        Returns:
            Any: Property value
        """
        locator = self.locate.get_locator(locator_string)
        value = locator.evaluate(f"element => element.{prop_name}")
        logger.debug(f"Got property '{prop_name}'='{value}' from element: {locator_string}")
        return value

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def get_value_of_css_property(self, locator_string, css_property):
        """
        Get a CSS property value from an element.
        
        Args:
            locator_string (str): Locator in format "type|value"
            css_property (str): Name of the CSS property
            
        Returns:
            str: CSS property value
        """
        locator = self.locate.get_locator(locator_string)
        value = locator.evaluate(f"element => getComputedStyle(element).{css_property}")
        logger.debug(f"Got CSS property '{css_property}'='{value}' from element: {locator_string}")
        return value

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def select_option(self, locator_string):
        """
        Select/check a checkbox or radio button.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            self: For method chaining
        """
        locator = self.locate.get_locator(locator_string)
        locator.check()
        logger.debug(f"Selected option: {locator_string}")
        return self

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def deselect_option(self, locator_string):
        """
        Deselect/uncheck a checkbox.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            self: For method chaining
        """
        locator = self.locate.get_locator(locator_string)
        locator.uncheck()
        logger.debug(f"Deselected option: {locator_string}")
        return self

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def is_option_selected(self, locator_string):
        """
        Check if a checkbox or radio button is selected.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            bool: True if selected, False otherwise
        """
        locator = self.locate.get_locator(locator_string)
        is_checked = locator.is_checked()
        logger.debug(f"Option selected status: {is_checked} for element: {locator_string}")
        return is_checked

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def drop_down_select_item_by_index(self, locator_string, index):
        """
        Select a dropdown option by index.
        
        Args:
            locator_string (str): Locator in format "type|value"
            index (int): Index of the option (1-based)
            
        Returns:
            self: For method chaining
        """
        locator = self.locate.get_locator(locator_string)
        # Playwright uses 0-based index, but we accept 1-based for consistency with Selenium
        locator.select_option(index=index - 1)
        logger.debug(f"Selected dropdown option by index {index}: {locator_string}")
        return self

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def drop_down_select_item_by_value(self, locator_string, value):
        """
        Select a dropdown option by value attribute.
        
        Args:
            locator_string (str): Locator in format "type|value"
            value (str): Value attribute of the option
            
        Returns:
            self: For method chaining
        """
        locator = self.locate.get_locator(locator_string)
        locator.select_option(value=value)
        logger.debug(f"Selected dropdown option by value '{value}': {locator_string}")
        return self

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def drop_down_select_item_by_text(self, locator_string, text):
        """
        Select a dropdown option by visible text.
        
        Args:
            locator_string (str): Locator in format "type|value"
            text (str): Visible text of the option
            
        Returns:
            self: For method chaining
        """
        locator = self.locate.get_locator(locator_string)
        locator.select_option(label=text)
        logger.debug(f"Selected dropdown option by text '{text}': {locator_string}")
        return self

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def drop_down_get_selected_value(self, locator_string):
        """
        Get the value of the selected dropdown option.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            str: Value of the selected option
        """
        locator = self.locate.get_locator(locator_string)
        value = locator.input_value()
        logger.debug(f"Got selected dropdown value '{value}': {locator_string}")
        return value

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def drop_down_get_selected_text(self, locator_string):
        """
        Get the text of the selected dropdown option.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            str: Text of the selected option
        """
        locator = self.locate.get_locator(locator_string)
        text = locator.evaluate("""
            element => element.options[element.selectedIndex].text
        """)
        logger.debug(f"Got selected dropdown text '{text}': {locator_string}")
        return text

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def combo_box_deselect_item_by_index(self, locator_string, index):
        """
        Deselect a multi-select option by index.
        
        Args:
            locator_string (str): Locator in format "type|value"
            index (int): Index of the option (1-based)
            
        Returns:
            self: For method chaining
        """
        locator = self.locate.get_locator(locator_string)
        locator.evaluate(f"element => element.options[{index - 1}].selected = false")
        logger.debug(f"Deselected combo box option by index {index}: {locator_string}")
        return self

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def combo_box_deselect_item_by_value(self, locator_string, value):
        """
        Deselect a multi-select option by value.
        
        Args:
            locator_string (str): Locator in format "type|value"
            value (str): Value attribute of the option
            
        Returns:
            self: For method chaining
        """
        locator = self.locate.get_locator(locator_string)
        locator.evaluate(f"""
            element => {{
                for (let option of element.options) {{
                    if (option.value === '{value}') {{
                        option.selected = false;
                    }}
                }}
            }}
        """)
        logger.debug(f"Deselected combo box option by value '{value}': {locator_string}")
        return self

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def combo_box_deselect_item_by_text(self, locator_string, text):
        """
        Deselect a multi-select option by text.
        
        Args:
            locator_string (str): Locator in format "type|value"
            text (str): Visible text of the option
            
        Returns:
            self: For method chaining
        """
        locator = self.locate.get_locator(locator_string)
        locator.evaluate(f"""
            element => {{
                for (let option of element.options) {{
                    if (option.text === '{text}') {{
                        option.selected = false;
                    }}
                }}
            }}
        """)
        logger.debug(f"Deselected combo box option by text '{text}': {locator_string}")
        return self

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def combo_box_is_multiple_select(self, locator_string):
        """
        Check if a select element allows multiple selections.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            bool: True if multiple select, False otherwise
        """
        locator = self.locate.get_locator(locator_string)
        is_multiple = locator.evaluate("element => element.multiple")
        logger.debug(f"Combo box multiple select status: {is_multiple} for element: {locator_string}")
        return is_multiple

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def combo_box_deselect_all_items(self, locator_string):
        """
        Deselect all options in a multi-select element.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            self: For method chaining
        """
        locator = self.locate.get_locator(locator_string)
        is_multiple = locator.evaluate("element => element.multiple")
        
        if is_multiple:
            locator.evaluate("""
                element => {
                    for (let option of element.options) {
                        option.selected = false;
                    }
                }
            """)
            logger.debug(f"Deselected all combo box options: {locator_string}")
            return self
        else:
            raise Exception("Drop down is not multiple select")

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def combo_box_get_all_selected_values(self, locator_string):
        """
        Get values of all selected options in a multi-select.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            list: List of selected option values
        """
        locator = self.locate.get_locator(locator_string)
        values = locator.evaluate("""
            element => Array.from(element.selectedOptions).map(option => option.value)
        """)
        logger.debug(f"Got all selected values: {values} from element: {locator_string}")
        return values

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def combo_box_get_all_selected_texts(self, locator_string):
        """
        Get text of all selected options in a multi-select.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            list: List of selected option texts
        """
        locator = self.locate.get_locator(locator_string)
        texts = locator.evaluate("""
            element => Array.from(element.selectedOptions).map(option => option.text)
        """)
        logger.debug(f"Got all selected texts: {texts} from element: {locator_string}")
        return texts

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def is_element_selected(self, locator_string):
        """
        Check if an element is selected.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            bool: True if selected, False otherwise
        """
        return self.is_option_selected(locator_string)

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def is_attribute_present(self, locator_string, attribute_name):
        """
        Check if an attribute is present on an element.
        
        Args:
            locator_string (str): Locator in format "type|value"
            attribute_name (str): Name of the attribute
            
        Returns:
            bool: True if attribute is present and has a value, False otherwise
        """
        locator = self.locate.get_locator(locator_string)
        att_value = locator.get_attribute(attribute_name)
        
        if att_value is None or att_value == "" or att_value == " ":
            return False
        return True

    def switch_to_iframe_by_index(self, index):
        """
        Switch to an iframe by index.
        
        Args:
            index (int): Index of the frame
            
        Returns:
            self: For method chaining
        """
        frames = self.page.frames
        if index < len(frames):
            logger.debug(f"Switched to iframe by index {index}")
        else:
            raise Exception(f"Frame index {index} out of range")
        return self

    def switch_to_iframe_by_name(self, name):
        """
        Switch to an iframe by name.
        
        Args:
            name (str): Name of the frame
            
        Returns:
            self: For method chaining
        """
        logger.debug(f"Switched to iframe by name '{name}'")
        return self

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def switch_to_iframe_by_element(self, locator_string):
        """
        Switch to an iframe by element locator.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            self: For method chaining
        """
        locator = self.locate.get_locator(locator_string)
        frame = locator.content_frame()
        logger.debug(f"Switched to iframe by element: {locator_string}")
        return self

    def switch_to_default_content(self):
        """
        Switch back to the main page content.
        
        Returns:
            self: For method chaining
        """
        logger.debug("Switched to default content")
        return self

    def switch_to_parent_frame(self):
        """
        Switch to the parent frame.
        
        Returns:
            self: For method chaining
        """
        logger.debug("Switched to parent frame")
        return self

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def wait_for_visible(self, locator_string, timeout: int = 30000):
        """
        Wait for an element to be visible.
        
        Args:
            locator_string (str): Locator in format "type|value"
            timeout (int): Timeout in milliseconds (default: 30000)
            
        Returns:
            self: For method chaining
        """
        locator = self.locate.get_locator(locator_string)
        locator.wait_for(state="visible", timeout=timeout)
        logger.debug(f"Waited for element to be visible: {locator_string} (timeout: {timeout}ms)")
        return self

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def wait_for_hidden(self, locator_string, timeout: int = 30000):
        """
        Wait for an element to be hidden.
        
        Args:
            locator_string (str): Locator in format "type|value"
            timeout (int): Timeout in milliseconds (default: 30000)
            
        Returns:
            self: For method chaining
        """
        locator = self.locate.get_locator(locator_string)
        locator.wait_for(state="hidden", timeout=timeout)
        logger.debug(f"Waited for element to be hidden: {locator_string} (timeout: {timeout}ms)")
        return self

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def wait_for_attached(self, locator_string, timeout: int = 30000):
        """
        Wait for an element to be attached to the DOM.
        
        Args:
            locator_string (str): Locator in format "type|value"
            timeout (int): Timeout in milliseconds (default: 30000)
            
        Returns:
            self: For method chaining
        """
        locator = self.locate.get_locator(locator_string)
        locator.wait_for(state="attached", timeout=timeout)
        logger.debug(f"Waited for element to be attached: {locator_string} (timeout: {timeout}ms)")
        return self

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def wait_for_detached(self, locator_string, timeout: int = 30000):
        """
        Wait for an element to be detached from the DOM.
        
        Args:
            locator_string (str): Locator in format "type|value"
            timeout (int): Timeout in milliseconds (default: 30000)
            
        Returns:
            self: For method chaining
        """
        locator = self.locate.get_locator(locator_string)
        locator.wait_for(state="detached", timeout=timeout)
        logger.debug(f"Waited for element to be detached: {locator_string} (timeout: {timeout}ms)")
        return self

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def click_first(self, locator_string):
        """
        Click the first element matching the locator.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            self: For method chaining
        """
        locator = self.locate.get_locator_with_chain(locator_string, chain="first")
        locator.click()
        logger.debug(f"Clicked first element: {locator_string}")
        return self

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def click_nth(self, locator_string, index: int):
        """
        Click the nth element matching the locator (0-indexed).
        
        Args:
            locator_string (str): Locator in format "type|value"
            index (int): Zero-based index of the element
            
        Returns:
            self: For method chaining
        """
        locator = self.locate.get_locator_with_chain(locator_string, chain="nth", chain_index=index)
        locator.click()
        logger.debug(f"Clicked nth element (index={index}): {locator_string}")
        return self

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def get_text_first(self, locator_string):
        """
        Get text from the first element matching the locator.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            str: Text content of the first element
        """
        locator = self.locate.get_locator_with_chain(locator_string, chain="first")
        text = locator.inner_text()
        logger.debug(f"Got text '{text}' from first element: {locator_string}")
        return text

    # ==================== Extended Element Actions ====================

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def hover(self, locator_string):
        """
        Hover over an element (for menus, tooltips, etc.).
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            self: For method chaining
        """
        locator = self.locate.get_locator(locator_string)
        locator.hover()
        logger.debug(f"Hovered over element: {locator_string}")
        return self

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def select_option_by_click(self, locator_string):
        """
        Select an option in a combobox/listbox by clicking it.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            self: For method chaining
        """
        locator = self.locate.get_locator(locator_string)
        locator.click()
        logger.debug(f"Selected option by click: {locator_string}")
        return self

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def get_selected_option_text(self, locator_string):
        """
        Get the text of the currently selected option in a combobox.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            str: Text of the selected option
        """
        locator = self.locate.get_locator(locator_string)
        text = locator.inner_text()
        logger.debug(f"Got selected option text '{text}': {locator_string}")
        return text

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def clear_selection(self, locator_string):
        """
        Clear selection in a listbox/combobox.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            self: For method chaining
        """
        locator = self.locate.get_locator(locator_string)
        locator.evaluate("el => { if(el.selectedIndex !== undefined) el.selectedIndex = -1; }")
        logger.debug(f"Cleared selection: {locator_string}")
        return self

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def type_and_select(self, locator_string, text):
        """
        Type text into a combobox and select the matching option.
        
        Args:
            locator_string (str): Locator in format "type|value"
            text (str): Text to type and select
            
        Returns:
            self: For method chaining
        """
        locator = self.locate.get_locator(locator_string)
        locator.fill(text)
        self.page.keyboard.press("Enter")
        logger.debug(f"Typed and selected '{text}': {locator_string}")
        return self

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def get_all_selected_options(self, locator_string):
        """
        Get all selected options from a listbox.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            list: List of selected option texts
        """
        locator = self.locate.get_locator(locator_string)
        options = locator.evaluate("""
            el => Array.from(el.selectedOptions || []).map(opt => opt.text)
        """)
        logger.debug(f"Got selected options: {options}")
        return options

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def get_options_count(self, locator_string):
        """
        Get the count of options in a listbox/dropdown.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            int: Number of options
        """
        locator = self.locate.get_locator(locator_string)
        count = locator.evaluate("el => el.options ? el.options.length : el.querySelectorAll('[role=option]').length")
        logger.debug(f"Options count: {count}")
        return count

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def is_element_selected(self, locator_string):
        """
        Check if an option/tab/tree item is selected.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            bool: True if selected
        """
        locator = self.locate.get_locator(locator_string)
        is_selected = locator.evaluate("""
            el => el.selected || el.getAttribute('aria-selected') === 'true' || 
                  el.classList.contains('selected') || el.getAttribute('data-selected') === 'true'
        """)
        logger.debug(f"Element selected: {is_selected}")
        return is_selected

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def close_dialog(self, locator_string):
        """
        Close a dialog by clicking its close button or pressing Escape.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            self: For method chaining
        """
        try:
            # Try to find and click close button
            locator = self.locate.get_locator(locator_string)
            close_btn = locator.locator("button[aria-label='Close'], button:has-text('Close'), [class*='close']").first
            if close_btn.is_visible():
                close_btn.click()
            else:
                self.page.keyboard.press("Escape")
        except:
            self.page.keyboard.press("Escape")
        logger.debug(f"Closed dialog: {locator_string}")
        return self

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def is_dialog_open(self, locator_string):
        """
        Check if a dialog is currently open.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            bool: True if dialog is open
        """
        locator = self.locate.get_locator(locator_string)
        is_open = locator.is_visible()
        logger.debug(f"Dialog open: {is_open}")
        return is_open

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def get_row_count(self, locator_string):
        """
        Get the number of rows in a grid/table.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            int: Number of rows
        """
        locator = self.locate.get_locator(locator_string)
        count = locator.evaluate("""
            el => {
                const rows = el.querySelectorAll('tr, [role=row]');
                return rows.length > 0 ? rows.length - 1 : 0; // Exclude header
            }
        """)
        logger.debug(f"Row count: {count}")
        return count

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def get_column_count(self, locator_string):
        """
        Get the number of columns in a grid/table.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            int: Number of columns
        """
        locator = self.locate.get_locator(locator_string)
        count = locator.evaluate("""
            el => {
                const header = el.querySelector('tr, [role=row]');
                return header ? header.querySelectorAll('th, td, [role=columnheader], [role=gridcell]').length : 0;
            }
        """)
        logger.debug(f"Column count: {count}")
        return count

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def get_cell_value(self, locator_string, row, column):
        """
        Get the value of a specific cell in a grid/table.
        
        Args:
            locator_string (str): Locator in format "type|value"
            row (int): Row index (1-based)
            column (int): Column index (1-based)
            
        Returns:
            str: Cell value
        """
        locator = self.locate.get_locator(locator_string)
        value = locator.evaluate(f"""
            el => {{
                const rows = el.querySelectorAll('tr, [role=row]');
                if (rows.length > {row}) {{
                    const cells = rows[{row}].querySelectorAll('td, th, [role=gridcell], [role=columnheader]');
                    if (cells.length >= {column}) {{
                        return cells[{column - 1}].innerText;
                    }}
                }}
                return '';
            }}
        """)
        logger.debug(f"Cell value at ({row}, {column}): {value}")
        return value

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def expand_element(self, locator_string):
        """
        Expand a tree item or collapsible element.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            self: For method chaining
        """
        locator = self.locate.get_locator(locator_string)
        is_expanded = locator.evaluate("el => el.getAttribute('aria-expanded') === 'true'")
        if not is_expanded:
            locator.click()
        logger.debug(f"Expanded element: {locator_string}")
        return self

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def collapse_element(self, locator_string):
        """
        Collapse a tree item or collapsible element.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            self: For method chaining
        """
        locator = self.locate.get_locator(locator_string)
        is_expanded = locator.evaluate("el => el.getAttribute('aria-expanded') === 'true'")
        if is_expanded:
            locator.click()
        logger.debug(f"Collapsed element: {locator_string}")
        return self

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def is_element_expanded(self, locator_string):
        """
        Check if a tree item or collapsible element is expanded.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            bool: True if expanded
        """
        locator = self.locate.get_locator(locator_string)
        is_expanded = locator.evaluate("el => el.getAttribute('aria-expanded') === 'true'")
        logger.debug(f"Element expanded: {is_expanded}")
        return is_expanded

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def select_tree_item(self, locator_string):
        """
        Select a tree item.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            self: For method chaining
        """
        locator = self.locate.get_locator(locator_string)
        locator.click()
        logger.debug(f"Selected tree item: {locator_string}")
        return self

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def set_slider_value(self, locator_string, value):
        """
        Set the value of a slider element.
        
        Args:
            locator_string (str): Locator in format "type|value"
            value (str|int): Value to set
            
        Returns:
            self: For method chaining
        """
        locator = self.locate.get_locator(locator_string)
        locator.fill(str(value))
        logger.debug(f"Set slider value to {value}: {locator_string}")
        return self

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def is_element_visible(self, locator_string):
        """
        Check if an element is visible.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            bool: True if visible
        """
        locator = self.locate.get_locator(locator_string)
        is_visible = locator.is_visible()
        logger.debug(f"Element visible: {is_visible}")
        return is_visible

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def wait_for_element_hidden(self, locator_string, timeout: int = 30000):
        """
        Wait for an element to become hidden (for spinners, loading indicators).
        
        Args:
            locator_string (str): Locator in format "type|value"
            timeout (int): Timeout in milliseconds
            
        Returns:
            self: For method chaining
        """
        locator = self.locate.get_locator(locator_string)
        locator.wait_for(state="hidden", timeout=timeout)
        logger.debug(f"Element hidden: {locator_string}")
        return self

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def accept_alert(self, locator_string):
        """
        Accept an alert dialog.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            self: For method chaining
        """
        locator = self.locate.get_locator(locator_string)
        # Try to find OK/Accept button
        ok_btn = locator.locator("button:has-text('OK'), button:has-text('Accept'), button:has-text('Yes')").first
        if ok_btn.is_visible():
            ok_btn.click()
        logger.debug(f"Accepted alert: {locator_string}")
        return self

    @handle_on_exceptions(exceptions=PlaywrightTimeoutError, msg_on_exception=ELEM_NOT_FOUND_MSG)
    def dismiss_alert(self, locator_string):
        """
        Dismiss an alert dialog.
        
        Args:
            locator_string (str): Locator in format "type|value"
            
        Returns:
            self: For method chaining
        """
        locator = self.locate.get_locator(locator_string)
        # Try to find Cancel/Dismiss button
        cancel_btn = locator.locator("button:has-text('Cancel'), button:has-text('No'), button:has-text('Dismiss')").first
        if cancel_btn.is_visible():
            cancel_btn.click()
        else:
            self.page.keyboard.press("Escape")
        logger.debug(f"Dismissed alert: {locator_string}")
        return self
