import os
from string import Template
import logging


class ConstantPlaywright:
    """
    Constants for Playwright POM Generator
    Based on the Selenium constants.py but adapted for Playwright
    """
    NOT_APPLICABLE = 'NA'
    DEFAULT_PROJECT_DIR = "ui_pytest"
    DEFAULT_POM_DIR = "pageobjects"

    SUPPORTED_COMMANDS = {"validate": "to read the json file and validating it",
                          "write": "to write the output files after reading and validating the json files",
                          "v": "shortcut for validate command",
                          "w": "shortcut for write command",
                          "help": "To show the available command"}

    # Logging format
    LOG_LEVEL = logging.INFO
    FRMT_STR = "%(asctime)s: %(levelname)s: %(funcName)s: Line:%(lineno)d %(message)s"
    DATE_STR = "%d/%m/%y %I:%M:%S %p"
    LOG_FILE_NAME = os.getcwd() + "/reports/logs/utility/output_playwright.log"

    # JSON File related constants
    SIZE_ZERO = 0

    # Json input keys
    ELEMENT_TYPE = 'elementType'
    ELEMENT_NAME = 'elementName'
    ELEMENT_ACTION_METHODS = 'elementActionMethods'
    LOCATOR_IDENTIFIER_TYPE = 'locatorIdentifierType'
    LOCATOR_IDENTIFIER_VALUE = 'locatorIdentifierValue'
    LOCATOR_TYPE_VALUE_SEPARATOR = '|'
    ELEMENT_VERFICATION_METHODS = 'elementVerificationMethods'
    PAGE_NAME = 'pageName'
    OPERATION = 'operation'
    LOCATERS = 'locators'

    PARENT_CLASS_NAME = 'parentClassName'
    CHILD_CLASS_NAMES = 'childClassNames'
    
    # Extended JSON keys for wait actions and locator chaining
    LOCATOR_CHAIN = 'locatorChain'
    WAIT_ACTION = 'waitAction'
    IS_DYNAMIC = 'isDynamic'
    DYNAMIC_PARAMETER = 'dynamicParameter'
    WAIT_ACTION_TYPE = 'type'
    WAIT_ACTION_TIMEOUT = 'timeout'
    WAIT_ACTION_STATE = 'state'

    # element types - extended for all UI components
    WEB_ELEMENT_TYPES = {
        'TextBox': 'tb',
        'Link': 'link',
        'Button': 'btn',
        'Image': 'img',
        'CheckBox': 'chk',
        'RadioButton': 'rbtn',
        'DropDown': 'ddn',
        'ComboBox': 'cmb',
        'TextArea': 'ta',
        'Iframe': 'ifr',
        'Label': 'lb',
        'Div': 'div',
        # Extended element types
        'ListBox': 'lst',
        'Option': 'opt',
        'MenuItem': 'mnu',
        'Menu': 'menu',
        'Tab': 'tab',
        'TabPanel': 'tpnl',
        'Dialog': 'dlg',
        'Grid': 'grd',
        'GridCell': 'cell',
        'Tree': 'tree',
        'TreeItem': 'titem',
        'Slider': 'sld',
        'Spinner': 'spn',
        'Alert': 'alrt',
        'Tooltip': 'tip'}

    # Element and corresponding supported action methods mapping (extended)
    WEB_ELE = {
        "TextBox": "getValue,clearText,setText,getAttribute",
        "DropDown": "selectByIndex,selectByValue,selectByText,getSelectedValue,getSelectedText",
        "Link": "click,getText",
        "Button": "click,doubleClick,getAttribute,getText",
        "Image": "doubleClick,click,getAttribute",
        "CheckBox": "check,unCheck,isChecked,getAttribute",
        "RadioButton": "selectRadioButton,isRadioButtonSelected,getAttribute",
        "ComboBox": "click,selectOption,getSelectedOption,clearSelection,typeAndSelect,selectByIndex,selectByValue,selectByText,getAllSelectedValues,getAllSelectedTexts,deselectByIndex,deselectByValue,deselectByText,deselectAll",
        "TextArea": "getValue,clearText,setText",
        "Label": "getText",
        "Div": "click,getText,getAttribute",
        "Iframe": "switchToIframeByIndex,switchToIframeByElement,switchToParentFrame,switchToDefaultContent",
        # Extended element types actions
        "ListBox": "click,selectOption,getSelectedOptions,clearSelection,getOptionsCount",
        "Option": "click,getText,isSelected",
        "MenuItem": "click,getText,hover",
        "Menu": "click,getText,hover",
        "Tab": "click,getText,isSelected",
        "TabPanel": "getText,isVisible",
        "Dialog": "getText,close,isOpen",
        "Grid": "click,getText,getRowCount,getCellValue,getColumnCount",
        "GridCell": "click,getText,doubleClick",
        "Tree": "click,expand,collapse,isExpanded",
        "TreeItem": "click,getText,expand,collapse,select,isExpanded",
        "Slider": "setValue,getValue,getAttribute",
        "Spinner": "isVisible,waitForHidden",
        "Alert": "getText,accept,dismiss",
        "Tooltip": "getText,isVisible"
    }

    # Action method mapping (extended for all element types)
    ACTION_MAP = {
        'setText': 'input_text,text',
        'getValue': 'get_value',
        'clearText': 'clear_value',
        'getText': 'get_text',
        'click': 'click',
        'doubleClick': 'double_click',
        'check': 'select_option',
        'unCheck': 'deselect_option',
        'isChecked': 'is_option_selected',
        'selectRadioButton': 'click',
        'isRadioButtonSelected': 'is_option_selected',
        'selectByIndex': 'drop_down_select_item_by_index,index',
        'selectByValue': 'drop_down_select_item_by_value,value',
        'selectByText': 'drop_down_select_item_by_text,text',
        'getSelectedValue': 'drop_down_get_selected_value',
        'getSelectedText': 'drop_down_get_selected_text',
        'getAllSelectedValues': 'combo_box_get_all_selected_values',
        'getAllSelectedTexts': 'combo_box_get_all_selected_texts',
        'deselectByIndex': 'combo_box_deselect_item_by_index,index',
        'deselectByValue': 'combo_box_deselect_item_by_value,value',
        'deselectByText': 'combo_box_deselect_item_by_text,text',
        'deselectAll': 'combo_box_deselect_all_items',
        'getAttribute': 'get_attribute,attribute',
        'switchToIframeByIndex': 'switch_to_iframe_by_index,index',
        'switchToIframeByElement': 'switch_to_iframe_by_element',
        'switchToParentFrame': 'switch_to_parent_frame',
        'switchToDefaultContent': 'switch_to_default_content',
        # Extended action methods
        'selectOption': 'select_option_by_click',
        'getSelectedOption': 'get_selected_option_text',
        'clearSelection': 'clear_selection',
        'typeAndSelect': 'type_and_select,text',
        'getSelectedOptions': 'get_all_selected_options',
        'getOptionsCount': 'get_options_count',
        'isSelected': 'is_element_selected',
        'hover': 'hover',
        'close': 'close_dialog',
        'isOpen': 'is_dialog_open',
        'getRowCount': 'get_row_count',
        'getCellValue': 'get_cell_value,row,column',
        'getColumnCount': 'get_column_count',
        'expand': 'expand_element',
        'collapse': 'collapse_element',
        'isExpanded': 'is_element_expanded',
        'select': 'select_tree_item',
        'setValue': 'set_slider_value,value',
        'isVisible': 'is_element_visible',
        'waitForHidden': 'wait_for_element_hidden',
        'accept': 'accept_alert',
        'dismiss': 'dismiss_alert',
    }

    # Supported Verification methods in JSON (extended)
    WEB_ELE_VER_MAP = {
        "TextBox": "verifyElementValue,verifyIsElementPresent",
        "DropDown": "verifyIsElementPresent,verifySelectedOption",
        "Link": "verifyElementText,verifyIsElementPresent",
        "Button": "verifyElementText,verifyIsElementPresent",
        "Image": "verifyIsElementPresent,verifyIsElementDisappeared",
        "CheckBox": "verifyIsElementPresent,verifyIsChecked",
        "RadioButton": "verifyIsElementPresent,verifyIsChecked",
        "ComboBox": "verifyIsElementPresent,verifySelectedOption,verifyOptionsCount",
        "TextArea": "verifyElementValue,verifyIsElementPresent",
        "Label": "verifyElementAttribute,verifyElementText,verifyIsElementPresent",
        "Div": "verifyIsElementPresent",
        "Iframe": "verifyIsElementPresent",
        # Extended element verification methods
        "ListBox": "verifyIsElementPresent,verifySelectedOption,verifyOptionsCount",
        "Option": "verifyIsElementPresent,verifyIsSelected",
        "MenuItem": "verifyIsElementPresent,verifyElementText",
        "Menu": "verifyIsElementPresent,verifyElementText",
        "Tab": "verifyIsElementPresent,verifyIsSelected,verifyElementText",
        "TabPanel": "verifyIsElementPresent,verifyIsVisible",
        "Dialog": "verifyIsElementPresent,verifyIsOpen",
        "Grid": "verifyIsElementPresent,verifyRowCount",
        "GridCell": "verifyIsElementPresent,verifyElementText",
        "Tree": "verifyIsElementPresent,verifyIsExpanded",
        "TreeItem": "verifyIsElementPresent,verifyIsExpanded,verifyIsSelected",
        "Slider": "verifyIsElementPresent,verifyElementValue",
        "Spinner": "verifyIsElementPresent,verifyIsVisible,verifyIsHidden",
        "Alert": "verifyIsElementPresent,verifyElementText",
        "Tooltip": "verifyIsElementPresent,verifyElementText,verifyIsVisible"
    }

    # Verification method to core method mapping (extended)
    VER_METHOD_MAP = {
        'verifyElementValue': 'is_value,value',
        'verifyElementText': 'is_text,text',
        'verifyElementState': 'is_enabled',
        'verifyElementAttribute': 'is_attribute_value,attribute,value',
        'verifyIsElementPresent': 'is_present',
        'verifyIsElementDisappeared': 'is_disappeared',
        # Extended verification methods
        'verifySelectedOption': 'is_option_selected_text,text',
        'verifyOptionsCount': 'is_options_count,count',
        'verifyIsChecked': 'is_checked',
        'verifyIsSelected': 'is_selected',
        'verifyIsVisible': 'is_visible',
        'verifyIsHidden': 'is_hidden',
        'verifyIsOpen': 'is_dialog_open',
        'verifyRowCount': 'is_row_count,count',
        'verifyIsExpanded': 'is_expanded'
    }

    # Method return type mapping (extended)
    METHOD_RETURN_MAP = {
        'setText': 'self',
        'getValue': 'return',
        'clearText': 'self',
        'getText': 'return',
        'click': 'self',
        'doubleClick': 'self',
        'check': 'self',
        'unCheck': 'self',
        'isChecked': 'return',
        'selectRadioButton': 'self',
        'isRadioButtonSelected': 'return',
        'selectByIndex': 'self',
        'selectByValue': 'self',
        'selectByText': 'self',
        'getAttribute': 'return',
        'getSelectedValue': 'return',
        'getSelectedText': 'return',
        'getAllSelectedValues': 'return',
        'getAllSelectedTexts': 'return',
        'deselectByIndex': 'self',
        'deselectByValue': 'self',
        'deselectByText': 'self',
        'deselectAll': 'self',
        'switchToIframeByIndex': 'self',
        'switchToIframeByElement': 'self',
        'switchToParentFrame': 'blank',
        'switchToDefaultContent': 'blank',
        'verifyElementValue': 'return',
        'verifyElementText': 'return',
        'verifyElementState': 'return',
        'verifyElementAttribute': 'return',
        'verifyIsElementPresent': 'return',
        'verifyIsElementDisappeared': 'return',
        # Extended method return types
        'selectOption': 'self',
        'getSelectedOption': 'return',
        'clearSelection': 'self',
        'typeAndSelect': 'self',
        'getSelectedOptions': 'return',
        'getOptionsCount': 'return',
        'isSelected': 'return',
        'hover': 'self',
        'close': 'self',
        'isOpen': 'return',
        'getRowCount': 'return',
        'getCellValue': 'return',
        'getColumnCount': 'return',
        'expand': 'self',
        'collapse': 'self',
        'isExpanded': 'return',
        'select': 'self',
        'setValue': 'self',
        'isVisible': 'return',
        'waitForHidden': 'self',
        'accept': 'self',
        'dismiss': 'self',
    }

    # Template strings
    SINGLE_TAB = '    '
    DOUBLE_TAB = str(SINGLE_TAB * 2)
    SINGLE_NEW_LINE = '\n'
    DOUBLE_NEW_LINE = '\n\n'
    PASS = "pass"
    ACTION_POM_DIR_NAME = "pw_actions"
    VERIFICATION_POM_DIR_NAME = "pw_verifications"
    COMBINED_POM_DIR_NAME = "pw_pages"  # Single directory for combined POMs

    BASE_CLASS_NAME = 'BasePagePlaywright'
    BASE_CLASS_PATH = "from collab.ui.base.base_page_playwright import BasePagePlaywright" + SINGLE_NEW_LINE
    BASE_CLASS_PATH_FOR_VERIFICATION = Template(
        'from projects.${project_folder_name}.${pom_dir_name}.pw_actions.${page_name} import ${page_name}' + SINGLE_NEW_LINE)
    BASE_CLASS_NAME_POSTFIX_TEXT = "Verification"

    DYNAMIC_VAR_REPLACER = "%s"
    DYNAMIC_VAR_POSTFIX = "_dynamic"
    DYNAMIC_NTH_PARAMETER = ", dynamic_text"
    DYNAMIC_VAR_FORMAT = ".format(dynamic_text)"

    CLASS_INITIALIZATION_STATEMENT = Template("class ${class_name}(${parent_class_name}):")
    CLASS_VARIABLE_INITIALIZATION_STATEMENT = Template('${variable_name} = "${variable_value}"')

    CLASS_CONSTRUCTOR_METHOD_INITIALIZATION = SINGLE_TAB + "def __init__(self, page):"
    CLASS_CONSTRUCTOR_METHOD_SUPER_STATEMENT = Template(DOUBLE_TAB + "super(${class_name}, self).__init__(page)")

    CLASS_METHOD_INITIALIZATION = Template(
        SINGLE_TAB + "def ${method_name}_${element_name}(self${parameters}):")
    CLASS_METHOD_CALL_STATEMENT = Template(
        DOUBLE_TAB + "${return_option}self.${associated_obj}.${method_name}(self.${element_name}${parameters})")
    CLASS_METHOD_CALL_STATEMENT_NO_PARAM = Template(
        DOUBLE_TAB + "${return_option}self.${associated_obj}.${method_name}()")
    CLASS_METHOD_RETURN_STATEMENT = Template(DOUBLE_TAB + "return ${return_obj}")

    # JSON PROPERTIES - Extended for Playwright with additional selector types
    JSON_POM_KEYS = ["pageName", "operation", "parentClassName", "childClassNames", "locators"]
    JSON_LOCATOR_KEYS = ["elementName", "elementType", "locatorIdentifierType", "locatorIdentifierValue",
                         "elementActionMethods", "elementVerificationMethods"]
    # Extended JSON locator keys (optional fields for wait actions and chaining)
    JSON_LOCATOR_EXTENDED_KEYS = ["locatorChain", "waitAction", "isDynamic", "dynamicParameter"]
    # Playwright supports more selector types including shadow DOM
    JSON_LOCATOR_IDENTIFIER_TYPES = ['id', 'name', 'class_name', 'tag_name', 'xpath', 'css_selector',
                                      'link_text', 'partial_link_text', 'text', 'role', 'data-testid', 'testid',
                                      'shadow', 'pierce']
    
    # Locator chaining types
    LOCATOR_CHAIN_TYPES = ['first', 'last', 'nth']
    LOCATOR_CHAIN_FIRST = 'first'
    LOCATOR_CHAIN_LAST = 'last'
    LOCATOR_CHAIN_NTH = 'nth'
    
    # Wait action types
    WAIT_ACTION_TYPES = ['wait_for_visible', 'wait_for_hidden', 'wait_for_attached', 'wait_for_detached', 'none']
    WAIT_ACTION_VISIBLE = 'wait_for_visible'
    WAIT_ACTION_HIDDEN = 'wait_for_hidden'
    WAIT_ACTION_ATTACHED = 'wait_for_attached'
    WAIT_ACTION_DETACHED = 'wait_for_detached'
    WAIT_ACTION_NONE = 'none'
    DEFAULT_WAIT_TIMEOUT = 30000
    
    # Wait action states
    WAIT_STATE_VISIBLE = 'visible'
    WAIT_STATE_HIDDEN = 'hidden'
    WAIT_STATE_ATTACHED = 'attached'
    WAIT_STATE_DETACHED = 'detached'

    # Function template
    DEF_STR = Template(
        SINGLE_TAB +
        "def ${action}_${element_name}(self$params):")
    COMM_STR = Template(
        DOUBLE_TAB +
        "# This is the function to perform ${action} on web element ${element_name}" + SINGLE_NEW_LINE)

    # Custom Methods Preservation Markers
    CUSTOM_METHODS_START_MARKER = "    # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE ====="
    CUSTOM_METHODS_END_MARKER = "    # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE ====="
    CUSTOM_METHODS_SECTION_TEMPLATE = Template('''
${start_marker}
    # Add your custom methods below this line. They will be preserved during POM regeneration.
${custom_methods}
${end_marker}
''')
    
    # Wait action code generation templates
    WAIT_ACTION_TEMPLATE = Template(
        DOUBLE_TAB + "# Wait for element to be ${state}" + SINGLE_NEW_LINE +
        DOUBLE_TAB + "self.do.wait_for_${wait_type}(self.${element_name}${dynamic_format}, timeout=${timeout})" + SINGLE_NEW_LINE
    )
    
    # Locator chain code templates
    LOCATOR_CHAIN_FIRST_CODE = ".first"
    LOCATOR_CHAIN_LAST_CODE = ".last"
    LOCATOR_CHAIN_NTH_CODE_TEMPLATE = Template(".nth(${index})")
    
    # Dynamic parameter handling
    DYNAMIC_PARAM_FORMAT_TEMPLATE = Template(".format(${params})")
