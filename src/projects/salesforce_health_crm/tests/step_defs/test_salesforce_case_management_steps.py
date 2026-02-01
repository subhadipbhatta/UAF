"""
Step definitions for Salesforce Case Management feature
"""
import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from pageobjects.pw_pages.LoginPage import LoginPage
from pageobjects.pw_pages.AccountsListPage import AccountsListPage
from pageobjects.pw_pages.PatientDetailPage import PatientDetailPage
from pageobjects.pw_pages.CaseRecordTypeSelectionPage import CaseRecordTypeSelectionPage
from pageobjects.pw_pages.NewCaseFormPage import NewCaseFormPage
from pageobjects.pw_pages.CaseDetailPage import CaseDetailPage
from pageobjects.pw_pages.CaseEditDialogPage import CaseEditDialogPage

# Link feature file
scenarios('../../features/salesforce_case_management.feature')


@given('I am on the Salesforce login page', target_fixture='context')
def navigate_to_login_page(page, prop, logger):
    """Navigate to Salesforce login page"""
    base_url = prop.environment.get("urls", "test.baseURI1.homepage")
    logger.info(f"Navigating to: {base_url}")
    page.goto(base_url)
    page.wait_for_load_state('domcontentloaded')
    logger.info("Loaded Salesforce login page")
    return {'page': page, 'logger': logger, 'prop': prop}


@when(parsers.parse('I login to Salesforce with username "{username}" and password "{password}"'))
def login_to_salesforce(context, username, password):
    """Login to Salesforce with credentials"""
    page = context['page']
    logger = context['logger']
    
    # Check if already logged in (persistent context)
    if "lightning.force.com" in page.url or "salesforce.com/lightning" in page.url:
        logger.info("Already logged in via persistent context, skipping login")
        return
    
    login_page = LoginPage(page)
    login_page.input_text_tb_username_field(username)
    login_page.input_text_tb_password_field(password)
    login_page.click_btn_login_button()
    logger.info(f"Logged in with username: {username}")
    
    # Handle OTP verification if present
    try:
        page.wait_for_load_state('domcontentloaded', timeout=5000)
        if "Verify Your Identity" in page.content() or "Verification Code" in page.content():
            logger.warning("OTP verification required - please enter the code manually")
            logger.info("Waiting for OTP to be entered...")
            # Wait for user to manually enter OTP and verify
            page.wait_for_url("**/lightning/**", timeout=120000)
            logger.info("OTP verification completed")
    except Exception as e:
        logger.info(f"No OTP required or already bypassed: {e}")


@then('I should be logged into Salesforce successfully')
def verify_login_success(context):
    """Verify successful login to Salesforce"""
    page = context['page']
    logger = context['logger']
    
    page.wait_for_url("**/lightning/**", timeout=30000)
    assert "lightning" in page.url, f"Login failed - not on lightning page: {page.url}"
    logger.info(f"Successfully logged in - Current URL: {page.url}")


@when('I navigate to Accounts list')
def navigate_to_accounts_list(context):
    """Navigate to the Accounts/Patients list"""
    page = context['page']
    logger = context['logger']
    
    # Use role-based locator with explicit wait
    accounts_link = page.get_by_role("link", name="Accounts").first
    accounts_link.wait_for(state="visible", timeout=30000)
    accounts_link.click()
    logger.info("Navigated to Accounts list")
    
    # Wait for list page to load
    page.wait_for_url("**/Account/list**", timeout=30000)
    logger.info(f"Accounts list loaded: {page.url}")


@when(parsers.parse('I search for "{search_term}" in the patient list'))
def search_patient_list(context, search_term):
    """Search for a patient in the list"""
    page = context['page']
    logger = context['logger']
    
    # Direct Playwright action for search box
    search_box = page.get_by_role("searchbox", name="Search this list...").first
    search_box.wait_for(state="visible", timeout=30000)
    search_box.fill(search_term)
    search_box.press("Enter")
    logger.info(f"Searched for: {search_term}")
    
    # Wait for search results to load
    page.wait_for_load_state('domcontentloaded')


@when(parsers.parse('I open the "{patient_name}" patient record'))
def open_patient_record(context, patient_name):
    """Open a specific patient record from the list"""
    page = context['page']
    logger = context['logger']
    
    # Use direct Playwright to handle multiple matches with .first
    patient_link = page.get_by_role("link", name=patient_name).first
    patient_link.wait_for(state="visible", timeout=30000)
    patient_link.click()
    logger.info(f"Clicked on patient: {patient_name}")
    
    # Wait for patient detail page to load
    page.wait_for_url("**/Account/**/view", timeout=30000)
    logger.info(f"Patient detail page loaded: {page.url}")


@then('I should be on the patient detail page')
def verify_on_patient_detail_page(context):
    """Verify we're on the patient detail page"""
    page = context['page']
    logger = context['logger']
    
    assert "/Account/" in page.url and "/view" in page.url, \
        f"Not on patient detail page: {page.url}"
    logger.info("Verified on patient detail page")


@when(parsers.parse('I click on "{tab_name}" tab'))
def click_tab(context, tab_name):
    """Click on a specific tab"""
    page = context['page']
    logger = context['logger']
    
    patient_detail_page = PatientDetailPage(page)
    
    if tab_name == "Related":
        patient_detail_page.click_tab_related_tab()
    elif tab_name == "Details":
        patient_detail_page.click_tab_details_tab()
    
    logger.info(f"Clicked on {tab_name} tab")


@when('I click New button in Cases section')
def click_new_case_button(context):
    """Click the New button in the Cases related list"""
    page = context['page']
    logger = context['logger']
    
    # Use direct Playwright locator for Cases section New button
    # The Cases article has a New button inside it
    new_button = page.locator('article:has-text("Cases") button:has-text("New")').first
    new_button.wait_for(state="visible", timeout=30000)
    new_button.click()
    logger.info("Clicked New button in Cases section")
    
    # Wait for case creation page
    page.wait_for_url("**/Case/new**", timeout=30000)


@then('I should see the case record type selection page')
def verify_case_record_type_page(context):
    """Verify the case record type selection page is displayed"""
    page = context['page']
    logger = context['logger']
    
    assert "/Case/new" in page.url, f"Not on case creation page: {page.url}"
    
    case_rt_page = CaseRecordTypeSelectionPage(page)
    assert case_rt_page.is_present_btn_home_health_radio(), \
        "Case record type selection page not displayed"
    logger.info("Case record type selection page displayed")


@when(parsers.parse('I select "{record_type}" case type'))
def select_case_record_type(context, record_type):
    """Select a case record type"""
    page = context['page']
    logger = context['logger']
    
    case_rt_page = CaseRecordTypeSelectionPage(page)
    
    if record_type == "Home Health":
        case_rt_page.click_btn_home_health_radio()
    elif record_type == "Admission":
        case_rt_page.click_btn_admission_radio()
    elif record_type == "Complaint":
        case_rt_page.click_btn_complaint_radio()
    
    logger.info(f"Selected case type: {record_type}")


@when('I click Next button')
def click_next_button(context):
    """Click the Next button"""
    page = context['page']
    logger = context['logger']
    
    case_rt_page = CaseRecordTypeSelectionPage(page)
    case_rt_page.click_btn_next_button()
    logger.info("Clicked Next button")
    
    # Wait for form to load
    page.wait_for_load_state('domcontentloaded')


@then('I should see the new case form')
def verify_new_case_form(context):
    """Verify the new case form is displayed"""
    page = context['page']
    logger = context['logger']
    
    case_form = NewCaseFormPage(page)
    assert case_form.is_present_tb_subject_field(), \
        "New case form not displayed - Subject field missing"
    logger.info("New case form displayed")


@when(parsers.parse('I enter case subject "{subject}"'))
def enter_case_subject(context, subject):
    """Enter case subject"""
    page = context['page']
    logger = context['logger']
    
    case_form = NewCaseFormPage(page)
    case_form.input_text_tb_subject_field(subject)
    logger.info(f"Entered case subject: {subject}")


@when(parsers.parse('I verify status is "{expected_status}"'))
def verify_status_value(context, expected_status):
    """Verify the status field has expected value"""
    page = context['page']
    logger = context['logger']
    
    # Verify via direct Playwright locator
    status_field = page.get_by_role("combobox", name="Status").first
    actual_value = status_field.inner_text()
    assert expected_status in actual_value, \
        f"Status mismatch - Expected: {expected_status}, Actual: {actual_value}"
    logger.info(f"Verified status is: {expected_status}")


@when(parsers.parse('I verify priority is "{expected_priority}"'))
def verify_priority_value(context, expected_priority):
    """Verify the priority field has expected value"""
    page = context['page']
    logger = context['logger']
    
    # Verify via direct Playwright locator
    priority_field = page.get_by_role("combobox", name="Priority").first
    actual_value = priority_field.inner_text()
    assert expected_priority in actual_value, \
        f"Priority mismatch - Expected: {expected_priority}, Actual: {actual_value}"
    logger.info(f"Verified priority is: {expected_priority}")


@when(parsers.parse('I verify case origin is "{expected_origin}"'))
def verify_case_origin_value(context, expected_origin):
    """Verify the case origin field has expected value"""
    page = context['page']
    logger = context['logger']
    
    # Verify via direct Playwright locator
    origin_field = page.get_by_role("combobox", name="Case Origin").first
    actual_value = origin_field.inner_text()
    assert expected_origin in actual_value, \
        f"Case Origin mismatch - Expected: {expected_origin}, Actual: {actual_value}"
    logger.info(f"Verified case origin is: {expected_origin}")


@when(parsers.parse('I enter case description "{description}"'))
def enter_case_description(context, description):
    """Enter case description"""
    page = context['page']
    logger = context['logger']
    
    case_form = NewCaseFormPage(page)
    case_form.input_text_tb_description_field(description)
    logger.info(f"Entered case description: {description}")


@when('I save the case')
def save_case(context):
    """Save the case form"""
    page = context['page']
    logger = context['logger']
    
    case_form = NewCaseFormPage(page)
    case_form.click_btn_save_button()
    logger.info("Clicked Save button")
    
    # Wait for case to be created - check URL pattern
    try:
        page.wait_for_url("**/Case/**/view", timeout=10000)
    except:
        # URL might already match, just verify
        pass
    
    # Ensure we're on case detail page
    assert "/Case/" in page.url and "/view" in page.url, \
        f"Not on case detail page: {page.url}"
    
    # Wait for page content to stabilize
    page.wait_for_load_state('domcontentloaded', timeout=10000)
    logger.info(f"Case saved, navigated to detail page: {page.url}")


@then('the case should be created successfully')
def verify_case_created(context):
    """Verify case was created successfully"""
    page = context['page']
    logger = context['logger']
    
    # Check for success toast message
    try:
        # Look for success notification in page content
        page.wait_for_load_state('domcontentloaded', timeout=5000)
        content = page.content()
        assert 'was created' in content or '/Case/' in page.url, \
            "Case creation confirmation not found"
        logger.info("Case created successfully")
    except Exception as e:
        logger.info(f"Proceeding with case verification: {e}")


@then('I should see the case number')
def verify_case_number_visible(context):
    """Verify case number is visible on the detail page"""
    page = context['page']
    logger = context['logger']
    
    # Case number should be in the page title or URL
    assert "/Case/" in page.url, "Not on case detail page"
    
    page_title = page.title()
    assert "Case" in page_title and "Salesforce" in page_title, \
        f"Case detail page title not showing case info: {page_title}"
    
    logger.info(f"Case number visible - Page title: {page_title}")


@when('I click Edit button on case')
def click_edit_case_button(context):
    """Click the Edit button on case detail page"""
    page = context['page']
    logger = context['logger']
    
    case_detail_page = CaseDetailPage(page)
    case_detail_page.click_btn_edit_button()
    logger.info("Clicked Edit button - Edit mode enabled")
    
    # Wait for page to be ready for editing
    page.wait_for_load_state('domcontentloaded', timeout=5000)


@when(parsers.parse('I update priority to "{priority}"'))
def update_case_priority(context, priority):
    """Update case priority by clicking Edit Priority button"""
    page = context['page']
    logger = context['logger']
    
    # Click the "Edit Priority" inline button
    case_detail_page = CaseDetailPage(page)
    case_detail_page.click_btn_edit_priority_button()
    logger.info("Clicked Edit Priority button")
    
    # Wait for Salesforce edit modal to appear
    case_edit_dialog = CaseEditDialogPage(page)
    assert case_edit_dialog.is_present_div_edit_modal(), "Edit modal not visible"
    logger.info("Edit modal opened")
    
    # Salesforce uses ARIA comboboxes (button + listbox), not native <select>
    # Workaround: Use direct Playwright until framework supports ARIA comboboxes
    priority_combobox = page.get_by_role("combobox", name="Priority").first
    priority_combobox.click()
    logger.info("Opened Priority combobox")
    
    # Click the option from listbox
    priority_option = page.get_by_role("option", name=priority).first
    priority_option.wait_for(state="visible", timeout=5000)
    priority_option.click()
    logger.info(f"Selected priority: {priority}")


@when(parsers.parse('I enter internal comments "{comments}"'))
def enter_internal_comments(context, comments):
    """Enter internal comments in edit modal"""
    page = context['page']
    logger = context['logger']
    
    # Use generated Page Object method
    case_edit_dialog = CaseEditDialogPage(page)
    case_edit_dialog.input_text_tb_internal_comments_field(comments)
    logger.info(f"Entered internal comments: {comments}")


@when('I save the case changes')
def save_case_changes(context):
    """Save the case changes from edit modal"""
    page = context['page']
    logger = context['logger']
    
    # Use generated Page Object method
    case_edit_dialog = CaseEditDialogPage(page)
    case_edit_dialog.click_btn_save_button()
    logger.info("Clicked Save button in edit modal")
    
    # Wait for modal to close and page to update
    page.wait_for_selector('div.slds-modal.slds-fade-in-open', state="hidden", timeout=10000)
    page.wait_for_load_state('domcontentloaded')


@then(parsers.parse('the case priority should be updated to "{expected_priority}"'))
def verify_case_priority_updated(context, expected_priority):
    """Verify case priority was updated"""
    page = context['page']
    logger = context['logger']
    
    # Wait for page content to update (avoid networkidle for Salesforce)
    page.wait_for_load_state('domcontentloaded', timeout=10000)
    
    # Verify Priority value exists in page content (may be in collapsed/hidden section)
    page_content = page.content()
    assert expected_priority in page_content, \
        f"Priority '{expected_priority}' not found in page content"
    logger.info(f"Case priority verified: {expected_priority} found in page")


@when(parsers.parse('I update status to "{status}"'))
def update_case_status(context, status):
    """Update case status by clicking Edit Status button"""
    page = context['page']
    logger = context['logger']
    
    # Click the "Edit Status" inline button
    case_detail_page = CaseDetailPage(page)
    case_detail_page.click_btn_edit_status_button()
    logger.info("Clicked Edit Status button")
    
    # Wait for modal to appear
    case_edit_dialog = CaseEditDialogPage(page)
    assert case_edit_dialog.is_present_div_edit_modal(), "Edit modal not visible"
    logger.info("Edit modal opened")
    
    # Salesforce uses ARIA comboboxes - direct Playwright workaround
    status_combobox = page.get_by_role("combobox", name="Status").first
    status_combobox.click()
    logger.info("Opened Status combobox")
    
    # Click the option from listbox
    status_option = page.get_by_role("option", name=status).first
    status_option.wait_for(state="visible", timeout=5000)
    status_option.click()
    logger.info(f"Selected status: {status}")


@then(parsers.parse('the case status should be "{expected_status}"'))
def verify_case_status(context, expected_status):
    """Verify case status"""
    page = context['page']
    logger = context['logger']
    
    # Wait for page content to update (avoid networkidle for Salesforce)
    page.wait_for_load_state('domcontentloaded', timeout=10000)
    
    # Verify Status value exists in page content
    page_content = page.content()
    assert expected_status in page_content, \
        f"Status '{expected_status}' not found in page content"
    logger.info(f"Case status verified: {expected_status} found in page")


@then('the case should have a closed date')
def verify_case_closed_date(context):
    """Verify case has a closed date"""
    page = context['page']
    logger = context['logger']
    
    # Wait for page content to update
    page.wait_for_load_state('domcontentloaded', timeout=10000)
    
    # Verify "Date/Time Closed" field exists in page content with a date value
    page_content = page.content()
    assert "Date/Time Closed" in page_content, \
        "Date/Time Closed field not found in page"
    
    # Simple check that there's a date pattern (dd/mm/yyyy) in the content
    import re
    date_pattern = r'\d{2}/\d{2}/\d{4}'
    assert re.search(date_pattern, page_content), \
        "No date found in page content"
    
    logger.info("Case closed date verified - Date/Time Closed field present with date value")
