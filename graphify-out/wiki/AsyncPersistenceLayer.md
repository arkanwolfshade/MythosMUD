# AsyncPersistenceLayer

> 114 nodes

## Key Concepts

- **AsyncPersistenceLayer** (256 connections) — `server/async_persistence.py`
- **test_async_persistence_delegates.py** (56 connections) — `server/tests/unit/infrastructure/test_async_persistence_delegates.py`
- **asyncio** (31 connections)
- **_stored_player()** (8 connections) — `server/tests/unit/infrastructure/test_async_persistence_delegates.py`
- **._fresh()** (7 connections) — `server/async_persistence.py`
- **test_apply_fear_adds_fear_in_one_registry_unit()** (7 connections) — `server/tests/unit/infrastructure/test_async_persistence_delegates.py`
- **test_damage_and_heal_run_the_wired_health_service()** (7 connections) — `server/tests/unit/infrastructure/test_async_persistence_delegates.py`
- **test_gain_occult_knowledge_starts_from_zero_in_one_registry_unit()** (7 connections) — `server/tests/unit/infrastructure/test_async_persistence_delegates.py`
- **test_adding_and_removing_effects_run_the_wired_effects_service()** (6 connections) — `server/tests/unit/infrastructure/test_async_persistence_delegates.py`
- **test_adjust_corruption_runs_the_wired_corruption_service()** (6 connections) — `server/tests/unit/infrastructure/test_async_persistence_delegates.py`
- **test_apply_lucidity_loss_and_gain_use_the_wired_adjuster()** (5 connections) — `server/tests/unit/infrastructure/test_async_persistence_delegates.py`
- **test_damage_without_the_health_service_refuses()** (5 connections) — `server/tests/unit/infrastructure/test_async_persistence_delegates.py`
- **test_fear_and_occult_without_the_adjuster_refuse()** (5 connections) — `server/tests/unit/infrastructure/test_async_persistence_delegates.py`
- **test_get_player_by_user_id_delegates()** (5 connections) — `server/tests/unit/infrastructure/test_async_persistence_delegates.py`
- **test_removing_effects_by_type_returns_how_many_the_player_had()** (5 connections) — `server/tests/unit/infrastructure/test_async_persistence_delegates.py`
- **.damage_player()** (4 connections) — `server/async_persistence.py`
- **.get_active_players_by_user_id()** (4 connections) — `server/async_persistence.py`
- **.get_player_by_user_id()** (4 connections) — `server/async_persistence.py`
- **.get_players_by_user_id()** (4 connections) — `server/async_persistence.py`
- **.get_players_not_clearly_alive()** (4 connections) — `server/async_persistence.py`
- **.heal_player()** (4 connections) — `server/async_persistence.py`
- **._health()** (4 connections) — `server/async_persistence.py`
- **.list_players()** (4 connections) — `server/async_persistence.py`
- **test_adjust_corruption_without_the_service_refuses()** (4 connections) — `server/tests/unit/infrastructure/test_async_persistence_delegates.py`
- **test_create_container_with_kwargs()** (4 connections) — `server/tests/unit/infrastructure/test_async_persistence_delegates.py`
- *... and 89 more nodes in this community*

## Relationships

- [PlayerSnapshot](PlayerSnapshot.md) (18 shared connections)
- [UUID](UUID.md) (17 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (15 shared connections)
- [player_snapshot.py](player_snapshot.py.md) (8 shared connections)
- [lucidity_registry](lucidity_registry.md) (7 shared connections)
- [container_endpoints_basic.py](container_endpoints_basic.py.md) (6 shared connections)
- [test_registry_stat_writers.py](test_registry_stat_writers.py.md) (6 shared connections)
- [RoomCacheLoader](RoomCacheLoader.md) (6 shared connections)
- [test_registry_corpse_death.py](test_registry_corpse_death.py.md) (5 shared connections)
- [combat_turn_participant_actions.py](combat_turn_participant_actions.py.md) (5 shared connections)
- [test_passive_lucidity_flux_service.py](test_passive_lucidity_flux_service.py.md) (5 shared connections)
- [test_registry_container_transfer.py](test_registry_container_transfer.py.md) (4 shared connections)

## Source Files

- `server/async_persistence.py`
- `server/tests/unit/infrastructure/test_async_persistence_core.py`
- `server/tests/unit/infrastructure/test_async_persistence_delegates.py`

## Audit Trail

- EXTRACTED: 351 (79%)
- INFERRED: 92 (21%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*