# test_corpse_lifecycle_decay.py

> 58 nodes

## Key Concepts

- **CorpseLifecycleService** (63 connections) — `server/services/corpse_lifecycle_service.py`
- **test_corpse_lifecycle_decay.py** (28 connections) — `server/tests/unit/services/test_corpse_lifecycle_decay.py`
- **CorpseServiceError** (23 connections) — `server/services/corpse_lifecycle_service.py`
- **asyncio** (18 connections)
- **CorpseNotFoundError** (7 connections) — `server/services/corpse_lifecycle_service.py`
- **_async_attr()** (7 connections) — `server/tests/unit/services/test_corpse_lifecycle_decay.py`
- **test_cleanup_decayed_corpse_not_corpse()** (6 connections) — `server/tests/unit/services/test_corpse_lifecycle_decay.py`
- **test_cleanup_all_decayed_corpses()** (5 connections) — `server/tests/unit/services/test_corpse_lifecycle_decay.py`
- **test_cleanup_decayed_corpse_delete_error()** (5 connections) — `server/tests/unit/services/test_corpse_lifecycle_decay.py`
- **test_cleanup_decayed_corpse_not_found()** (5 connections) — `server/tests/unit/services/test_corpse_lifecycle_decay.py`
- **test_cleanup_decayed_corpse_success()** (5 connections) — `server/tests/unit/services/test_corpse_lifecycle_decay.py`
- **test_cleanup_decayed_corpses_in_room()** (5 connections) — `server/tests/unit/services/test_corpse_lifecycle_decay.py`
- **test_get_all_decayed_corpses()** (5 connections) — `server/tests/unit/services/test_corpse_lifecycle_decay.py`
- **test_get_all_decayed_corpses_non_corpse()** (5 connections) — `server/tests/unit/services/test_corpse_lifecycle_decay.py`
- **test_get_all_decayed_corpses_timezone_aware_utc()** (5 connections) — `server/tests/unit/services/test_corpse_lifecycle_decay.py`
- **test_get_all_decayed_corpses_uses_real_time_not_mythos_time()** (5 connections) — `server/tests/unit/services/test_corpse_lifecycle_decay.py`
- **test_get_decayed_corpses_in_room_non_corpse()** (5 connections) — `server/tests/unit/services/test_corpse_lifecycle_decay.py`
- **test_get_decayed_corpses_in_room_with_decayed()** (5 connections) — `server/tests/unit/services/test_corpse_lifecycle_decay.py`
- **corpse_service()** (4 connections) — `server/tests/unit/services/test_corpse_lifecycle_decay.py`
- **test_cleanup_all_decayed_corpses_handles_errors()** (4 connections) — `server/tests/unit/services/test_corpse_lifecycle_decay.py`
- **test_cleanup_decayed_corpses_in_room_handles_errors()** (4 connections) — `server/tests/unit/services/test_corpse_lifecycle_decay.py`
- **test_get_all_decayed_corpses_empty()** (4 connections) — `server/tests/unit/services/test_corpse_lifecycle_decay.py`
- **test_get_all_decayed_corpses_validation_error()** (4 connections) — `server/tests/unit/services/test_corpse_lifecycle_decay.py`
- **test_get_decayed_corpses_in_room_empty()** (4 connections) — `server/tests/unit/services/test_corpse_lifecycle_decay.py`
- **test_get_decayed_corpses_in_room_validation_error()** (4 connections) — `server/tests/unit/services/test_corpse_lifecycle_decay.py`
- *... and 33 more nodes in this community*

## Relationships

- [corpse_lifecycle_service.py](corpse_lifecycle_service.py.md) (23 shared connections)
- [test_corpse_lifecycle_service.py](test_corpse_lifecycle_service.py.md) (11 shared connections)
- [ContainerComponent](ContainerComponent.md) (7 shared connections)
- [_corpse_component](_corpse_component.md) (6 shared connections)
- [game_tick_status_effects.py](game_tick_status_effects.py.md) (5 shared connections)
- [test_registry_corpse_death.py](test_registry_corpse_death.py.md) (5 shared connections)
- [MythosTickScheduler](MythosTickScheduler.md) (3 shared connections)
- [CombatDeathHandler](CombatDeathHandler.md) (3 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (2 shared connections)
- [test_combat_death_handler.py](test_combat_death_handler.py.md) (2 shared connections)
- [FakeDatabase](FakeDatabase.md) (1 shared connections)
- [corpse_service](corpse_service.md) (1 shared connections)

## Source Files

- `server/services/corpse_lifecycle_service.py`
- `server/tests/unit/services/test_corpse_lifecycle_decay.py`
- `server/tests/unit/services/test_corpse_lifecycle_service.py`

## Audit Trail

- EXTRACTED: 137 (78%)
- INFERRED: 39 (22%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*