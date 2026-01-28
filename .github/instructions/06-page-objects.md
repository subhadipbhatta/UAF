# Page Object Update Rules

## Custom Methods Preservation (Built-in Support)

The POM generator now **automatically preserves custom methods** when regenerating page objects. Custom methods must be placed between special markers in the generated file.

### How Custom Methods Preservation Works

1. **Add custom methods between the markers** in any generated page object file:
   ```python
   # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
   # Add your custom methods below this line. They will be preserved during POM regeneration.
   
   def login_with_credentials(self, username: str, password: str):
       """Custom composite method for login flow."""
       self.input_text_tb_username_field(username)
       self.input_text_tb_password_field(password)
       self.click_btn_login_button()
       return self
   
   def search_and_select_patient(self, patient_name: str):
       """Custom method using wait actions and chaining from JSON."""
       # These methods already include wait actions and chaining from page JSON
       # All methods use class variables (self.link_patient_link_dynamic.format(patient_name))
       # NO hardcoded f-strings or direct Playwright calls
       self.input_text_tb_search_input(patient_name)
       self.page.keyboard.press("Enter")
       # Wait and click handled automatically - uses JSON-driven class variable
       self.click_link_patient_link_dynamic(patient_name)  # Uses wait_for_visible + first chaining
       return self
   
   def login_as_standard_user(self):
       """Login with standard_user credentials."""
       return self.login_with_credentials("standard_user", "secret_sauce")
   
   # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====
   ```

2. **When POM generator runs**, it will:
   - Read the existing page object file
   - Extract custom methods between the markers
   - Regenerate all standard methods from JSON
   - Re-insert the preserved custom methods
   - Log: `(custom methods preserved)` to confirm preservation

3. **CRITICAL: Do NOT remove or modify the marker lines**
   - `# ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====`
   - `# ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====`

### Alternative: Inheritance Pattern (Legacy Approach)

For complex customizations, you can still use inheritance:

1. **Create a custom page class** that inherits from the generated page object
2. **Place custom methods in the child class**
3. **Example structure:**
   ```
   pageobjects/
   ├── pw_pages/           # AUTO-GENERATED (with marker-based custom methods)
   │   └── LoginPage.py
   └── custom/             # ALTERNATIVE: Inheritance-based custom methods
       └── LoginPageCustom.py
   ```

4. **Custom Page Object Pattern:**
   ```python
   # pageobjects/custom/LoginPageCustom.py
   from projects.<project_name>.pageobjects.pw_pages.LoginPage import LoginPage
   
   class LoginPageCustom(LoginPage):
       """Custom methods that extend the generated LoginPage."""
       
       def login_with_credentials(self, username: str, password: str):
           """Custom composite method for login flow."""
           self.input_text_tb_username_field(username)
           self.input_text_tb_password_field(password)
           self.click_btn_login_button()
   ```

5. **Import custom page objects in step definitions:**
   ```python
   # Use custom page object with preserved methods
   from projects.<project_name>.pageobjects.custom.LoginPageCustom import LoginPageCustom
   ```

## Page JSON Update Process

When updating existing page JSONs after additional E2E browsing, use the **PageJsonManager** utility for safe updates:

```python
from collab.ui.utils.pom_generator.page_json_manager import PageJsonManager, create_element

manager = PageJsonManager('projects/my_project')

# Step 1: Check existing elements
existing = manager.get_existing_element_names('cart_page.json')
print(f"Existing elements: {existing}")

# Step 2: Create new elements from E2E browsing snapshots
new_elements = [
    create_element('new_button', 'Button', 'css_selector', '[data-test=new-btn]'),
    create_element('new_field', 'TextBox', 'id', 'new-field'),
]

# Step 3: Compare and add (automatically preserves existing, validates new)
result = manager.add_elements('cart_page.json', new_elements)
print(f"Added: {result['added']}, Skipped: {result['skipped_existing']}")
```

### Manual Process (Alternative)

If not using the utility:

1. **Navigate through the application again** using `mcp_playwright_browser_navigate()` and related MCP tools
2. **Take fresh snapshots** with `mcp_playwright_browser_snapshot()` on each page
3. **Read the existing JSON file first**
4. **Compare freshly scanned elements with existing locators by `elementName`**
5. **Identify NEW elements** not present in the existing file (based on actual snapshot data)
6. **Validate new element methods** against framework-supported methods
7. **Append only validated new locators** to the existing JSON array
8. **NEVER modify existing element definitions** - preserve as-is
9. **Write the updated JSON** back to the file

### Safe Update Example - Using PageJsonManager (Recommended)

```python
from collab.ui.utils.pom_generator.page_json_manager import PageJsonManager, create_element

manager = PageJsonManager('projects/my_project')

# Create new elements from E2E browsing
new_elements = [
    create_element('remove_tshirt_button', 'Button', 'css_selector', "[data-test='remove-tshirt']"),
    create_element('fleece_jacket_button', 'Button', 'css_selector', "[data-test='remove-fleece']"),
]

# Add elements - automatically preserves existing, validates, and creates backup
result = manager.add_elements('cart_page.json', new_elements)

print(f"Existing preserved: {result['existing_count']}")
print(f"New elements added: {result['added']}")
print(f"Skipped (existing): {result['skipped_existing']}")
print(f"Skipped (invalid): {result['skipped_invalid']}")
```

### Safe Update Example - Manual Approach

```python
# Read existing
with open(page_json_path, 'r') as f:
    existing_json = json.load(f)

# Get existing element names
existing_elements = {loc["elementName"] for loc in existing_json[0]["locators"]}

# Filter and validate new locators (from fresh E2E browsing snapshots)
validated_new_locators = []
for loc in freshly_scanned_locators:
    if loc["elementName"] not in existing_elements:
        # Validate methods before adding
        if validate_methods(loc["elementType"], loc["elementActionMethods"], loc["elementVerificationMethods"]):
            validated_new_locators.append(loc)

# Append only validated new elements
existing_json[0]["locators"].extend(validated_new_locators)
```
