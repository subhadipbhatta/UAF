Following are the steps to setup a new project:

### ⚠️ CRITICAL: Copy Complete Template Folder

**DO NOT** generate configuration files from scratch. **ALWAYS** copy the entire pre-configured project template.

#### Step 1: Copy Entire Template Folder (ONE COMMAND!)

Using PowerShell:
```powershell
$project_name = "your_project_name"
Copy-Item -Path "configuration/project_template" -Destination "src/projects/$project_name" -Recurse
```

Or using CMD:
```cmd
xcopy configuration\project_template src\projects\your_project_name\ /E /I /H
```

#### Step 2: Customize ONLY Credentials (2 Values!)

Edit `src/projects/<project_name>/configuration/common/config.ini`:
```ini
[credentials]
username=amit_mittal-qpmg@force.com  # ← Update if needed
password=epam@1234                    # ← Update if needed
```

Optional: Edit `src/projects/<project_name>/configuration/environments/qa.ini` for org-specific details.

#### Step 3: Verify Template Copied Successfully

Using PowerShell:
```powershell
$project_name = "your_project_name"
$config_file = "src/projects/$project_name/configuration/common/config.ini"

if (!(Test-Path $config_file)) {
    Write-Error "Config file missing!"
} elseif ((Get-Item $config_file).Length -eq 0) {
    Write-Error "Config file is empty!"
} else {
    Write-Host "Template copied successfully!" -ForegroundColor Green
}
```

Or using CMD:
```cmd
if not exist "src\projects\your_project_name\configuration\common\config.ini" (
    echo Error: Config file missing!
) else (
    echo Template copied successfully!
)
```

### What's Included in Template

The template (`configuration/project_template/`) contains:
- ✅ All configuration files (logger.ini, pytest.ini, config.ini, qa.ini, conftest.py)
- ✅ Complete directory structure (features/, pageobjects/, tests/, etc.)
- ✅ Pre-configured fixtures and hooks
- ✅ Empty placeholder files for generated content

### Template Structure

```
configuration/project_template/     ← Copy this ENTIRE folder
├── configuration/
│   ├── common/
│   │   ├── config.ini             ← Update credentials only
│   │   └── logger.ini             ← DON'T TOUCH
│   └── environments/
│       └── qa.ini                 ← Optional updates
├── features/                      ← You'll generate files here
├── pageobjects/pw_pages/          ← You'll generate files here
├── pagejsons_playwright/          ← You'll generate files here
├── tests/
│   ├── conftest.py                ← DON'T TOUCH
│   └── step_defs/                 ← You'll generate files here
├── reports/                       ← Auto-populated
├── pytest.ini                     ← DON'T TOUCH
└── README.md                      ← Template documentation
```

### Configuration Recovery

If template copy fails or files become corrupted:
1. **Delete** the incomplete project folder
2. **Re-copy** the entire template folder
3. **Restore** credentials customization
4. **Resume** the automation

### DO NOT

- ❌ Generate configuration files from scratch
- ❌ Copy individual files (copy ENTIRE folder)
- ❌ Modify logger.ini, pytest.ini, or conftest.py
- ❌ Skip verification step