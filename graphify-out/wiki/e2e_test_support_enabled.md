# e2e_test_support_enabled

> 7 nodes

## Key Concepts

- **e2e_test_support_enabled()** (8 connections) — `server/api/admin/e2e_test_support.py`
- **api/admin/__init__.py** (8 connections) — `server/api/admin/__init__.py`
- **test_the_routes_are_mounted_only_for_the_e2e_environment_on_the_e2e_database()** (4 connections) — `server/tests/unit/api/test_e2e_test_support.py`
- **test_the_database_is_not_even_consulted_outside_the_e2e_environment()** (3 connections) — `server/tests/unit/api/test_e2e_test_support.py`
- **MonkeyPatch** (2 connections)
- **True only on the e2e server: logging environment ``e2e_test`` and the…** (1 connections) — `server/api/admin/e2e_test_support.py`
- **Admin API module for MythosMUD. This module provides administrative API…** (1 connections) — `server/api/admin/__init__.py`

## Relationships

- [test_e2e_test_support.py](test_e2e_test_support.py.md) (4 shared connections)
- [factory.py](factory.py.md) (3 shared connections)
- [e2e_test_support.py](e2e_test_support.py.md) (2 shared connections)
- [NATSSubjectManager](NATSSubjectManager.md) (1 shared connections)
- [dialogue_definitions_api.py](dialogue_definitions_api.py.md) (1 shared connections)
- [server/dependencies.py](server-dependencies.py.md) (1 shared connections)
- [models/user.py](models-user.py.md) (1 shared connections)

## Source Files

- `server/api/admin/__init__.py`
- `server/api/admin/e2e_test_support.py`
- `server/tests/unit/api/test_e2e_test_support.py`

## Audit Trail

- EXTRACTED: 20 (100%)
- INFERRED: 0 (0%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*