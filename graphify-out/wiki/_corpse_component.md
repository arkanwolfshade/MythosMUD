# _corpse_component

> 18 nodes

## Key Concepts

- **_RecordingRoom** (7 connections) — `server/tests/unit/services/test_corpse_lifecycle_service.py`
- **_corpse_component()** (7 connections) — `server/tests/unit/services/test_corpse_lifecycle_service.py`
- **test_register_corpse_on_room_adds_summary()** (5 connections) — `server/tests/unit/services/test_corpse_lifecycle_service.py`
- **test_register_corpse_on_room_skips_objects_that_are_not_rooms()** (5 connections) — `server/tests/unit/services/test_corpse_lifecycle_service.py`
- **test_register_corpse_on_room_skips_async_room_lookup()** (4 connections) — `server/tests/unit/services/test_corpse_lifecycle_service.py`
- **test_register_corpse_on_room_survives_missing_room()** (4 connections) — `server/tests/unit/services/test_corpse_lifecycle_service.py`
- **test_register_corpse_on_room_without_sync_lookup_is_a_noop()** (4 connections) — `server/tests/unit/services/test_corpse_lifecycle_service.py`
- **test_unregister_corpse_from_room_removes_by_id()** (4 connections) — `server/tests/unit/services/test_corpse_lifecycle_service.py`
- **.add_container()** (1 connections) — `server/tests/unit/services/test_corpse_lifecycle_service.py`
- **.__init__()** (1 connections) — `server/tests/unit/services/test_corpse_lifecycle_service.py`
- **.remove_container()** (1 connections) — `server/tests/unit/services/test_corpse_lifecycle_service.py`
- **Room stand-in with real methods: the service checks rooms with a…** (1 connections) — `server/tests/unit/services/test_corpse_lifecycle_service.py`
- **#711: the owner is dead when container.created fires, so room_state must carry…** (1 connections) — `server/tests/unit/services/test_corpse_lifecycle_service.py`
- **An awaitable room means this layer is async-only here; skip rather than block.** (1 connections) — `server/tests/unit/services/test_corpse_lifecycle_service.py`
- **Registration is best-effort: a missing room must not fail corpse creation.** (1 connections) — `server/tests/unit/services/test_corpse_lifecycle_service.py`
- **Decay cleanup drops the corpse from the in-memory room too.** (1 connections) — `server/tests/unit/services/test_corpse_lifecycle_service.py`
- **Anything without the Room container methods is skipped, not called.** (1 connections) — `server/tests/unit/services/test_corpse_lifecycle_service.py`
- **The same gap seen from the caller: no lookup means no registration, and no…** (1 connections) — `server/tests/unit/services/test_corpse_lifecycle_service.py`

## Relationships

- [test_corpse_lifecycle_service.py](test_corpse_lifecycle_service.py.md) (9 shared connections)
- [test_corpse_lifecycle_decay.py](test_corpse_lifecycle_decay.py.md) (6 shared connections)
- [object](object.md) (1 shared connections)

## Source Files

- `server/tests/unit/services/test_corpse_lifecycle_service.py`

## Audit Trail

- EXTRACTED: 32 (97%)
- INFERRED: 1 (3%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*