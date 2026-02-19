# API Test Generation Summary

**Spec URL:** https://petstore.swagger.io/v2/swagger.json
**Base URL:** https://petstore.swagger.io/v2
**Project:** src/projects/petstore_api01
**Generated:** 2025-06-19

## Resources

| Tag | Path Object | Endpoints | Helper |
|-----|------------|-----------|--------|
| pet | `pet.py` | 8 | `pet_helper.py` |

## Tests

| File | Class | Test Methods |
|------|-------|-------------|
| `test_pet.py` | `TestPet` | `test_create_pet`, `test_get_pet_by_id`, `test_update_pet_status`, `test_delete_pet`, `test_find_pets_by_status` |

## Files Generated

- `path_objects/__init__.py`
- `path_objects/pet.py`
- `path_objects/client.py`
- `path_objects/helpers/__init__.py`
- `path_objects/helpers/pet_helper.py`
- `tests/__init__.py`
- `tests/api/__init__.py`
- `tests/api/conftest.py`
- `tests/api/test_pet.py`
- `configuration/common/config.ini`
- `configuration/environments/qa.ini`

## Validation

- Import check: ✅ PASSED
- Files verified: 11/11
- Tests executed: ✅ 5/5 PASSED (16.10s)

## Run Commands

```
pytest tests/api/ -v --html=reports/report.html --self-contained-html
pytest tests/api/ -v --junitxml=reports/junit.xml
```
