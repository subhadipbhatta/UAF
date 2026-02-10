# Web App Locator Strategy

**Pre-requisite:** Load `.github/instructions/page-json-format.instructions.md` first for schema, element types, and validation rules. This file covers generic web app XPath patterns only.

---

## Mandatory: XPath Only

For all web apps using this agent, `locatorIdentifierType` MUST be `"xpath"`. Do NOT use `"css_selector"`, `"id"`, or `"role"` -- convert everything to XPath.

---

## XPath Priority Order

When building XPaths from a page snapshot, prefer attributes in this order:

1. **`data-testid` / `data-test`** -- most stable, test-specific
   ```
   //*[@data-testid='login-button']
   //*[@data-test='username']
   ```
2. **`id`** (if not auto-generated) -- unique and fast
   ```
   //*[@id='email-input']
   ```
3. **`name`** -- reliable for form elements
   ```
   //input[@name='password']
   ```
4. **`aria-label` / `role`** -- accessible and descriptive
   ```
   //button[@aria-label='Submit form']
   //*[@role='dialog']//button[text()='Close']
   ```
5. **`placeholder` / `title` / visible text** -- readable, context-aware
   ```
   //input[@placeholder='Search...']
   //a[@title='Home']
   //button[normalize-space()='Sign In']
   ```
6. **Structural XPath** -- last resort, combine tag + attribute
   ```
   //form[@class='login-form']//input[1]
   //div[contains(@class,'modal')]//button[text()='OK']
   ```

---

## Common XPath Patterns

### Input Fields (TextBox)
```
//input[@id='username']
//input[@name='email']
//input[@placeholder='Enter your email']
//input[@type='password' and @name='pass']
//textarea[@id='comments']
```

### Buttons
```
//button[@id='submit-btn']
//button[normalize-space()='Login']
//button[@type='submit']
//input[@type='submit' and @value='Send']
//button[contains(@class,'primary') and text()='Save']
```

### Links
```
//a[@href='/dashboard']
//a[normalize-space()='Forgot Password?']
//a[@title='View Profile']
//a[contains(@class,'nav-link') and text()='Home']
```

### Labels
```
//label[@for='email']
//label[contains(text(),'Username')]
//span[contains(@class,'error-message')]
//h1[text()='Welcome']
//p[@class='description']
```

### Checkboxes
```
//input[@type='checkbox' and @id='agree-terms']
//input[@type='checkbox' and @name='remember_me']
```

### Radio Buttons
```
//input[@type='radio' and @value='male']
//input[@type='radio' and @name='plan']
```

### Native DropDown (`<select>`)
```
//select[@id='country']
//select[@name='state']
```
Use element type `DropDown` with prefix `dd_`. Single locator is sufficient.

### Images
```
//img[@alt='Company Logo']
//img[contains(@src,'avatar')]
```

### Tables / Grids
```
//table[@id='data-table']
//table[contains(@class,'results')]//tr
//table//td[text()='${cell_value}']
```

### Modals / Dialogs
```
//div[@role='dialog']
//div[contains(@class,'modal')]//h2[text()='Confirm']
//div[@role='dialog']//button[text()='Cancel']
```

---

## Custom DropDown: Multi-Element Pattern

When the page uses a custom dropdown (not a native `<select>`), use multiple locators:

**2-Element pattern (trigger + option):**
```json
{
  "elementName": "btn_sort_trigger",
  "elementType": "Button",
  "locatorIdentifierType": "xpath",
  "locatorIdentifierValue": "//button[@data-testid='sort-dropdown']",
  "elementActionMethods": "click",
  "elementVerificationMethods": "",
  "locatorChain": "first",
  "isDynamic": false,
  "dynamicParameter": ""
},
{
  "elementName": "opt_sort_value",
  "elementType": "Option",
  "locatorIdentifierType": "xpath",
  "locatorIdentifierValue": "//li[@role='option' and normalize-space()='${sort_option}']",
  "elementActionMethods": "click",
  "elementVerificationMethods": "",
  "locatorChain": "first",
  "isDynamic": true,
  "dynamicParameter": "sort_option"
}
```

**3-Element pattern (trigger + search + option):**
```json
{
  "elementName": "btn_search_dropdown",
  "elementType": "Button",
  "locatorIdentifierType": "xpath",
  "locatorIdentifierValue": "//div[contains(@class,'dropdown-trigger')]",
  "elementActionMethods": "click",
  "elementVerificationMethods": "",
  "locatorChain": "first",
  "isDynamic": false,
  "dynamicParameter": ""
},
{
  "elementName": "tb_dropdown_search",
  "elementType": "TextBox",
  "locatorIdentifierType": "xpath",
  "locatorIdentifierValue": "//input[@placeholder='Search...']",
  "elementActionMethods": "setText",
  "elementVerificationMethods": "",
  "locatorChain": "first",
  "isDynamic": false,
  "dynamicParameter": ""
},
{
  "elementName": "opt_dropdown_value",
  "elementType": "Option",
  "locatorIdentifierType": "xpath",
  "locatorIdentifierValue": "//li[@role='option' and contains(normalize-space(),'${search_value}')]",
  "elementActionMethods": "click",
  "elementVerificationMethods": "",
  "locatorChain": "first",
  "isDynamic": true,
  "dynamicParameter": "search_value"
}
```

Usage in test:
```python
page_obj.click_btn_search_dropdown()
page_obj.input_text_tb_dropdown_search("Item A")
page.wait_for_timeout(500)
page_obj.click_opt_dropdown_value_dynamic("Item A")
```

---

## Anti-Patterns (NEVER Use)

| Bad | Why | Fix |
|---|---|---|
| `/html/body/div[1]/div[3]/form/input[2]` | Absolute path, breaks on any DOM change | Use attributes: `//input[@name='email']` |
| `//*[@class='sc-1a2b3c']` | Auto-generated class, changes every build | Use `data-testid`, `id`, or text |
| `//div[3]/button` | Index-based, fragile | Add context: `//div[@id='actions']//button[text()='Save']` |
| `//div[contains(@class,'css-1x2y3z')]` | CSS module hash, unstable | Use `@role`, `@aria-label`, or text |
| `//body//*[text()='Submit']` | Too broad, matches unrelated elements | Scope to parent: `//form[@id='login']//button[text()='Submit']` |

---

## Custom DropDown Handling in Tests

When a page uses custom dropdowns (not native `<select>`), use the multi-element pattern:

```python
# 2-element: trigger + option
page_obj.click_btn_sort_trigger()
page_obj.click_opt_sort_value_dynamic("Price: Low to High")

# 3-element: trigger + search + option
page_obj.click_btn_search_dropdown()
page_obj.input_text_tb_dropdown_search("Item A")
page.wait_for_timeout(500)
page_obj.click_opt_dropdown_value_dynamic("Item A")
```

---

## Rules Summary

- ALWAYS use `locatorIdentifierType: "xpath"`
- PREFER `data-testid` / `id` / `name` attributes over text or class
- SCOPE XPaths to the nearest stable ancestor when attributes are not unique
- USE `normalize-space()` for text matching to handle whitespace
- USE `contains()` for partial class or attribute matches
- SET `isDynamic: true` + `dynamicParameter` for any locator with `${variable}`
- NEVER use absolute XPaths starting from `/html/body/...`
- NEVER rely on auto-generated class names or index-only selectors
