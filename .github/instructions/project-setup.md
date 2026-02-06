Following are the steps to setup a new project:

### ⚠️ CRITICAL: Copy Complete Template Folder

**DO NOT** generate configuration files from scratch. **ALWAYS** copy the entire pre-configured project template.

#### Step 1: Copy Entire Template Folder (ONE COMMAND!)

```python
import shutil

# Copy entire template folder to new project location
project_name = "your_project_name"
shutil.copytree(
    "configuration/project_template",
    f"src/projects/{project_name}"
)
```

Or using shell:
```bash
cp -r configuration/project_template src/projects/your_project_name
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

```python
from pathlib import Path

project_path = Path(f"src/projects/{project_name}")
config_file = project_path / "configuration/common/config.ini"

assert config_file.exists(), "Config file missing!"
assert config_file.stat().st_size > 0, "Config file is empty!"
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