# TestCatatoniaRegistry

> 14 nodes

## Key Concepts

- **TestCatatoniaRegistry** (26 connections) — `server/tests/unit/services/test_catatonia_registry.py`
- **.test_get_snapshot_is_copy()** (3 connections) — `server/tests/unit/services/test_catatonia_registry.py`
- **.test_on_catatonia_cleared_not_registered()** (3 connections) — `server/tests/unit/services/test_catatonia_registry.py`
- **.test_on_catatonia_cleared_with_uuid()** (3 connections) — `server/tests/unit/services/test_catatonia_registry.py`
- **.test_on_catatonia_entered_with_string()** (3 connections) — `server/tests/unit/services/test_catatonia_registry.py`
- **.test_on_catatonia_entered_with_uuid()** (3 connections) — `server/tests/unit/services/test_catatonia_registry.py`
- **.test_on_sanitarium_failover_debounced_does_not_invoke_callback_twice()** (3 connections) — `server/tests/unit/services/test_catatonia_registry.py`
- **Test on_catatonia_cleared handles player not in registry.** (1 connections) — `server/tests/unit/services/test_catatonia_registry.py`
- **Test suite for CatatoniaRegistry class.** (1 connections) — `server/tests/unit/services/test_catatonia_registry.py`
- **Test get_snapshot returns a copy, not a reference.** (1 connections) — `server/tests/unit/services/test_catatonia_registry.py`
- **Second on_sanitarium_failover within debounce window does not invoke callback.** (1 connections) — `server/tests/unit/services/test_catatonia_registry.py`
- **Test on_catatonia_entered with UUID player_id.** (1 connections) — `server/tests/unit/services/test_catatonia_registry.py`
- **Test on_catatonia_entered with string player_id.** (1 connections) — `server/tests/unit/services/test_catatonia_registry.py`
- **Test on_catatonia_cleared removes player from registry.** (1 connections) — `server/tests/unit/services/test_catatonia_registry.py`

## Relationships

- [CatatoniaRegistry](CatatoniaRegistry.md) (7 shared connections)
- [test_catatonia_registry.py](test_catatonia_registry.py.md) (3 shared connections)
- [.test_on_catatonia_cleared_with_string](test_on_catatonia_cleared_with_string.md) (1 shared connections)
- [.test_on_sanitarium_failover_with_uuid](test_on_sanitarium_failover_with_uuid.md) (1 shared connections)
- [.test_on_sanitarium_failover_with_string](test_on_sanitarium_failover_with_string.md) (1 shared connections)
- [.test_on_sanitarium_failover_with_sync_callback](test_on_sanitarium_failover_with_sync_callback.md) (1 shared connections)
- [.test_on_sanitarium_failover_callback_exception](test_on_sanitarium_failover_callback_exception.md) (1 shared connections)
- [.test_is_catatonic_with_uuid](test_is_catatonic_with_uuid.md) (1 shared connections)
- [.test_is_catatonic_with_string](test_is_catatonic_with_string.md) (1 shared connections)
- [.test_is_catatonic_after_cleared](test_is_catatonic_after_cleared.md) (1 shared connections)
- [.test_get_snapshot_empty](test_get_snapshot_empty.md) (1 shared connections)
- [.test_get_snapshot_with_players](test_get_snapshot_with_players.md) (1 shared connections)

## Source Files

- `server/tests/unit/services/test_catatonia_registry.py`

## Audit Trail

- EXTRACTED: 37 (97%)
- INFERRED: 1 (3%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*