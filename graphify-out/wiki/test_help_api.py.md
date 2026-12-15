# test_help_api.py

> 16 nodes

## Key Concepts

- **test_help_api.py** (21 connections) — `server/tests/unit/api/test_help_api.py`
- **get_help_docs()** (12 connections) — `server/api/help.py`
- **user_is_admin()** (8 connections) — `server/api/item_catalog.py`
- **_user()** (5 connections) — `server/tests/unit/api/test_help_api.py`
- **test_a_player_gets_the_documentation_without_admin_commands()** (4 connections) — `server/tests/unit/api/test_help_api.py`
- **test_an_admin_also_gets_the_admin_commands()** (4 connections) — `server/tests/unit/api/test_help_api.py`
- **test_user_is_admin_accepts_superusers_and_rejects_everyone_else()** (3 connections) — `server/tests/unit/api/test_help_api.py`
- **test_the_v1_router_registers_the_help_route()** (2 connections) — `server/tests/unit/api/test_help_api.py`
- **asyncio** (2 connections)
- **test_the_route_is_mounted_and_requires_authentication()** (1 connections) — `server/tests/unit/api/test_help_api.py`
- **test_the_router_produces_a_valid_openapi_schema()** (1 connections) — `server/tests/unit/api/test_help_api.py`
- **Depends** (1 connections)
- **get** (1 connections)
- **Return every command and guide the caller may see.** (1 connections) — `server/api/help.py`
- **True for admin and superuser accounts; shared by the REST routes that filter by…** (1 connections) — `server/api/item_catalog.py`
- **Unit tests for the help API (GET /v1/api/help).** (1 connections) — `server/tests/unit/api/test_help_api.py`

## Relationships

- [help_content.py](help_content.py.md) (9 shared connections)
- [User](User.md) (5 shared connections)
- [test_item_catalog.py](test_item_catalog.py.md) (3 shared connections)
- [factory.py](factory.py.md) (3 shared connections)
- [fastapi_integration.py](fastapi_integration.py.md) (1 shared connections)
- [models/user.py](models-user.py.md) (1 shared connections)

## Source Files

- `server/api/help.py`
- `server/api/item_catalog.py`
- `server/tests/unit/api/test_help_api.py`

## Audit Trail

- EXTRACTED: 45 (100%)
- INFERRED: 0 (0%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*