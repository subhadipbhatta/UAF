# API Swagger-to-Framework Strategy

Maps Swagger/OpenAPI specs to the collab framework's requests-based pattern (`BasePath` + `@Methods` decorators).

---

## 1. Spec Parsing

### Extract these fields

| Swagger 2.0 field | OpenAPI 3.x field | Maps to |
|---|---|---|
| `host` + `basePath` | `servers[0].url` | `base_url` in `qa.ini` |
| `tags[].name` | `tags[].name` | Resource class names |
| `paths.<path>.<method>.operationId` | same | Python method name |
| `paths.<path>.<method>.tags[0]` | same | Which resource class gets the method |
| `paths.<path>.<method>.parameters` | `parameters` + `requestBody` | Method arguments |
| `paths.<path>.<method>.responses` | same | Assertion status codes |
| `definitions` | `components.schemas` | Sample request/response data |

Group endpoints by their first tag to build the resource map.

---

## 2. Method Naming Convention

### From operationId (preferred)

Convert camelCase to snake_case:
- `addPet` → `add_pet`
- `getPetById` → `get_pet_by_id`
- `findPetsByStatus` → `find_pets_by_status`
- `createUsersWithListInput` → `create_users_with_list_input`

### From path (fallback when no operationId)

| HTTP Method | Path | Generated Name |
|---|---|---|
| `GET` | `/pet` | `get_all_pets` |
| `GET` | `/pet/{petId}` | `get_pet_by_id` |
| `POST` | `/pet` | `create_pet` |
| `PUT` | `/pet` | `update_pet` |
| `DELETE` | `/pet/{petId}` | `delete_pet_by_id` |
| `GET` | `/pet/findByStatus` | `find_pet_by_status` |

---

## 3. Decorator Mapping

| HTTP Method | Decorator |
|---|---|
| GET | `@Methods.get(path="...", path_params=[...])` |
| POST | `@Methods.post(path="...", path_params=[...])` |
| PUT | `@Methods.put(path="...", path_params=[...])` |
| DELETE | `@Methods.delete(path="...", path_params=[...])` |

- `path_params` ONLY when path contains `{variable}` placeholders; omit otherwise
- Path parameter names in decorator list MUST match function argument names exactly
- Path parameters become positional args before `**kwargs`
- Method body is always `pass`

---

## 4. Class & File Naming

| Tag value | Class name | File name |
|---|---|---|
| `pet` | `Pet` | `pet.py` |
| `store` | `Store` | `store.py` |
| `user` | `User` | `user.py` |
| `pet-food` | `PetFood` | `pet_food.py` |
| `UserManagement` | `UserManagement` | `user_management.py` |

---

## 5. Schema-to-Sample-Data Mapping

When generating test request bodies from Swagger schema definitions:

| Swagger/JSON type | format | Sample value |
|---|---|---|
| `string` | (none) | `"test_string"` |
| `string` | `email` | `"test@example.com"` |
| `string` | `date-time` | `"2026-01-15T10:30:00Z"` |
| `string` | `date` | `"2026-01-15"` |
| `string` | `uri` / `url` | `"https://example.com"` |
| `string` | `password` | `"Test@1234"` |
| `string` | enum `["a","b","c"]` | First enum value: `"a"` |
| `integer` | `int64` | `0` (or auto-increment) |
| `integer` | `int32` | `1` |
| `number` | `float` / `double` | `9.99` |
| `boolean` | | `true` |
| `array` | | `[<sample of items type>]` |
| `object` | | Recurse into `properties` |

**Rules:**
- Only include `required` fields in minimal sample; include all fields in full sample
- Do NOT include `id` in create requests (server-generated)
- Use the first enum value as default for enum strings
- For nested objects (`$ref`), resolve the reference and recurse

---

## 6. Helper Generation Criteria

Generate a helper ONLY for resources that have **both**:
- A create endpoint (POST)
- A delete endpoint (DELETE)

Helper method naming: `perform_<action>` (e.g., `perform_create_and_get_id`, `perform_delete_by_id`).

---

## 7. Configuration Mapping

The `BasePath` class reads:
```python
self.base_url = self.config.environment.get("urls", "base_url")
```

So derive from spec:
- Swagger 2.0: `<scheme>://<host><basePath>` → `base_url` in `qa.ini`
- OpenAPI 3.x: `servers[0].url` → `base_url` in `qa.ini`
