---
applyTo: src/projects/**/features/**/*.feature, src/projects/**/tests/**/*_steps.py
---

# Scenario Coverage (MANDATORY)

## ⚠️ CRITICAL: Complete Coverage Required

**NEVER implement partial scenarios.** All user-provided steps MUST be implemented before declaring completion.

---

## Phase 0: Scenario Analysis (MANDATORY FIRST STEP)

When user provides test steps, **IMMEDIATELY** perform this analysis:

### 1. Count and List All Steps
```
User provided: 23 steps
Steps 1-10: Patient creation flow
Steps 11-13: Patient verification and search
Steps 14-19: Care Plan creation
Steps 20-21: Care Plan verification
Steps 22-23: Dashboard verification
```

### 2. Identify Unique Pages Required
```
Pages needed:
- LoginPage (steps 1)
- HomeDashboardPage (steps 2, 21-23)
- AccountsListPage (steps 2-3, 11-13)
- RecordTypeSelectionPage (step 4)
- NewPatientFormPage (steps 5-10)
- PatientDetailPage (steps 11, 13, 14, 20)
- CarePlanFormPage (steps 14-19)
- CarePlanDetailPage (step 20)
```

### 3. Create Step Tracker (MANDATORY)
Before ANY implementation, create a tracker:

```
## Scenario Step Tracker

| # | Step Description | Page | Status |
|---|-----------------|------|--------|
| 1 | Login with credentials | LoginPage | ⏳ Pending |
| 2 | Navigate to Accounts | HomeDashboard, AccountsList | ⏳ Pending |
| 3 | Click New button | AccountsListPage | ⏳ Pending |
| 4 | Select Person Account type | RecordTypeSelectionPage | ⏳ Pending |
| 5 | Enter first/last name | NewPatientFormPage | ⏳ Pending |
| ... | ... | ... | ⏳ Pending |
| 23 | Verify care plan in widget | HomeDashboardPage | ⏳ Pending |

Total: 0/23 implemented
```

---

## Step Coverage Rules

### Rule 1: Track Every Step
Each user-provided step MUST have a corresponding:
- Feature file step (Gherkin)
- Step definition (Python)
- Page Object method (if UI interaction)

### Rule 2: Update Tracker During Implementation
```
| # | Step Description | Page | Status |
|---|-----------------|------|--------|
| 1 | Login with credentials | LoginPage | ✅ Done |
| 2 | Navigate to Accounts | HomeDashboard | ✅ Done |
| 3 | Click New button | AccountsListPage | 🔄 In Progress |
| 4 | Select Person Account type | RecordTypeSelectionPage | ⏳ Pending |
```

### Rule 3: Never Declare Complete Until All Steps Done
```
# ❌ WRONG - Partial implementation
"Test passed successfully" (but only 10/23 steps implemented)

# ✅ CORRECT - Full implementation
"All 23 steps implemented. Test passed."
```

---

## Feature File Completeness Check

### Before Writing Feature File
Map ALL user steps to Gherkin steps:

```gherkin
# User Step 1: Login to Salesforce Health Cloud
When the user enters username "{username}"
And the user enters password "{password}"
And the user clicks the login button

# User Step 2: Navigate to Accounts/Patients list
And the user clicks the app launcher button
And the user searches for "Accounts" in app launcher
And the user selects "Accounts" from the search results

# ... ALL remaining steps must be mapped
```

### Completeness Validation
```python
# Count steps in feature file
feature_steps = count_gherkin_steps("feature_file.feature")
user_steps = 23  # from user's request

assert feature_steps >= user_steps, f"Missing steps: {user_steps - feature_steps}"
```

---

## Page Coverage Matrix

### Required Analysis
For each page identified, ensure:

| Page | JSON Created | POM Generated | Steps Using It |
|------|-------------|---------------|----------------|
| LoginPage | ✅ | ✅ | 1 |
| HomeDashboardPage | ✅ | ✅ | 2, 21, 22, 23 |
| AccountsListPage | ✅ | ✅ | 3, 11, 12, 13 |
| RecordTypeSelectionPage | ✅ | ✅ | 4 |
| NewPatientFormPage | ✅ | ✅ | 5, 6, 7, 8, 9, 10 |
| PatientDetailPage | ✅ | ⏳ | 11, 13, 14, 20 |
| CarePlanFormPage | ⏳ | ⏳ | 15, 16, 17, 18, 19 |
| CarePlanDetailPage | ⏳ | ⏳ | 20 |

---

## Implementation Workflow with Coverage

### Phase 1: Analysis (MANDATORY)
1. Parse user steps → Create numbered list
2. Identify pages needed
3. Create step tracker
4. **Confirm with user**: "I identified 23 steps across 8 pages. Proceeding with implementation."

### Phase 2: Browse & Capture (Per Page Group)
1. Browse pages for steps 1-10
2. Create Page JSONs for those pages
3. Update tracker: steps 1-10 marked "Page JSON Done"
4. Browse pages for steps 11-23
5. Create remaining Page JSONs
6. Update tracker: all steps marked "Page JSON Done"

### Phase 3: Generate Artifacts
1. Generate POMs for ALL pages
2. Write feature file with ALL steps
3. Write step definitions for ALL steps
4. Update tracker: all steps marked "Artifacts Done"

### Phase 4: Validate & Execute
1. Run full test
2. Fix failures
3. Verify ALL steps execute
4. Update tracker: all steps marked "✅ Verified"

---

## Phased Execution for Large Scenarios

For scenarios with 20+ steps, execute in phases but **track all steps**:

### Phase Boundaries
```
Phase 1: Steps 1-10 (Login, Navigation, Create Patient)
Phase 2: Steps 11-15 (Verify Patient, Start Care Plan)
Phase 3: Steps 16-23 (Complete Care Plan, Verify Dashboard)
```

### Between Phases
- Save state
- Report progress: "Completed Phase 1 (10/23 steps). Starting Phase 2."
- Continue until ALL phases complete

### Final Report
```
## Scenario Completion Report

Total Steps: 23
Implemented: 23
Verified: 23

Phase 1 (Steps 1-10): ✅ Complete
Phase 2 (Steps 11-15): ✅ Complete
Phase 3 (Steps 16-23): ✅ Complete

All steps implemented and verified.
```

---

## Validation Checklist (Pre-Completion)

Before declaring scenario complete:

- [ ] All user steps listed in tracker
- [ ] All tracker items marked ✅
- [ ] Feature file contains ALL steps
- [ ] Step definitions implement ALL steps
- [ ] Page JSONs exist for ALL pages
- [ ] POMs generated for ALL pages
- [ ] Tests execute ALL steps
- [ ] All tests pass

**If ANY checkbox is unchecked, scenario is NOT complete.**

---

## Error Recovery

### If Interrupted Mid-Implementation
1. Check tracker for last completed step
2. Resume from next pending step
3. Continue until all complete

### If Partial Test Passes
```
# ❌ WRONG
"10 steps passed" → Stop

# ✅ CORRECT
"10 steps passed, 13 steps remaining" → Continue implementation
```
