# test_registry_row_writers.py

> 25 nodes

## Key Concepts

- **test_registry_row_writers.py** (26 connections) — `server/tests/unit/game/test_registry_row_writers.py`
- **_Lookup** (8 connections) — `server/tests/unit/game/test_registry_row_writers.py`
- **_seeker()** (8 connections) — `server/tests/unit/game/test_registry_row_writers.py`
- **asyncio** (8 connections)
- **make_last_active_toucher()** (7 connections) — `server/container/bundles/combat.py`
- **_row_changes()** (6 connections) — `server/tests/unit/game/test_registry_row_writers.py`
- **test_admin_status_is_one_sync_column_write()** (6 connections) — `server/tests/unit/game/test_registry_row_writers.py`
- **test_teleport_into_an_instance_clone_is_allowed()** (6 connections) — `server/tests/unit/game/test_registry_row_writers.py`
- **test_teleport_writes_only_the_room_in_one_sync_unit()** (6 connections) — `server/tests/unit/game/test_registry_row_writers.py`
- **test_last_active_is_a_lazy_unit_the_sweep_writes()** (5 connections) — `server/tests/unit/game/test_registry_row_writers.py`
- **test_teleport_without_a_registry_refuses_and_writes_nothing()** (5 connections) — `server/tests/unit/game/test_registry_row_writers.py`
- **test_admin_grant_for_an_unknown_player_fails_and_caches_nothing()** (4 connections) — `server/tests/unit/game/test_registry_row_writers.py`
- **.__init__()** (3 connections) — `server/tests/unit/game/test_registry_row_writers.py`
- **test_the_persistence_layer_records_last_active_through_the_toucher()** (3 connections) — `server/tests/unit/game/test_registry_row_writers.py`
- **test_the_persistence_layer_refuses_last_active_when_not_wired()** (3 connections) — `server/tests/unit/game/test_registry_row_writers.py`
- **UUID** (3 connections)
- **.get_player_by_name()** (2 connections) — `server/tests/unit/game/test_registry_row_writers.py`
- **SimpleNamespace** (2 connections)
- **.get_room_by_id()** (1 connections) — `server/tests/unit/game/test_registry_row_writers.py`
- **LastActiveToucher** (1 connections)
- **parametrize** (1 connections)
- **Record a player's activity as a lazy player registry unit (ADR-029 step 8c-ii);…** (1 connections) — `server/container/bundles/combat.py`
- **The last legacy writers of ``players`` row values, as player registry units…** (1 connections) — `server/tests/unit/game/test_registry_row_writers.py`
- **The columns and stats keys of the one ``update_player_row`` call the units made.** (1 connections) — `server/tests/unit/game/test_registry_row_writers.py`
- **What update_player_location reads from the persistence layer: the destination…** (1 connections) — `server/tests/unit/game/test_registry_row_writers.py`

## Relationships

- [lucidity_registry](lucidity_registry.md) (4 shared connections)
- [LoggedHTTPException](LoggedHTTPException.md) (4 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (3 shared connections)
- [UserManager](UserManager.md) (3 shared connections)
- [AsyncPersistenceLayer](AsyncPersistenceLayer.md) (3 shared connections)
- [FakeDatabase](FakeDatabase.md) (2 shared connections)
- [LucidityHarness](LucidityHarness.md) (2 shared connections)
- [test_container_bundles.py](test_container_bundles.py.md) (1 shared connections)
- [PlayerRegistry](PlayerRegistry.md) (1 shared connections)
- [GameClientV2.tsx](GameClientV2.tsx.md) (1 shared connections)
- [player_service.py](player_service.py.md) (1 shared connections)
- [event_types.py](event_types.py.md) (1 shared connections)

## Source Files

- `server/container/bundles/combat.py`
- `server/tests/unit/game/test_registry_row_writers.py`

## Audit Trail

- EXTRACTED: 64 (88%)
- INFERRED: 9 (12%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*