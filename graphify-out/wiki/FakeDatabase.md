# FakeDatabase

> 114 nodes

## Key Concepts

- **FakeDatabase** (110 connections) — `server/tests/fixtures/shared/player_registry.py`
- **raw_row()** (63 connections) — `server/tests/fixtures/shared/player_registry.py`
- **test_registry.py** (59 connections) — `server/tests/unit/game/player_registry/test_registry.py`
- **_registry()** (49 connections) — `server/tests/unit/game/player_registry/test_registry.py`
- **RegistrySettings** (47 connections) — `server/game/player_registry/registry.py`
- **_one()** (34 connections) — `server/tests/unit/game/player_registry/test_registry.py`
- **test_registry_residency_wiring.py** (22 connections) — `server/tests/unit/container/test_registry_residency_wiring.py`
- **test_tutorial_placement.py** (15 connections) — `server/tests/unit/realtime/test_tutorial_placement.py`
- **FakeLoader** (13 connections) — `server/tests/unit/game/player_registry/fakes.py`
- **_Death** (12 connections) — `server/tests/unit/services/test_corpse_lifecycle_service.py`
- **._init_player_registry()** (12 connections) — `server/container/bundles/game.py`
- **place_in_instance()** (11 connections) — `server/game/instance_state.py`
- **_container_write()** (11 connections) — `server/tests/unit/game/player_registry/test_registry.py`
- **_Harness** (9 connections) — `server/tests/unit/commands/test_logout_last_active.py`
- **make_pinned_players()** (8 connections) — `server/container/bundles/game.py`
- **test_a_saved_room_that_no_longer_exists_is_repaired_as_the_player_loads()** (8 connections) — `server/tests/unit/container/test_registry_residency_wiring.py`
- **test_placement_commits_the_room_and_the_instance_in_one_synchronous_unit()** (8 connections) — `server/tests/unit/realtime/test_tutorial_placement.py`
- **make_room_checked_loader()** (7 connections) — `server/container/bundles/game.py`
- **_event()** (7 connections) — `server/tests/unit/game/player_registry/test_registry.py`
- **test_failed_lazy_flush_stays_dirty_backs_off_and_alerts()** (7 connections) — `server/tests/unit/game/player_registry/test_registry.py`
- **.second()** (6 connections) — `server/tests/unit/app/test_game_tick_lucidity_drain.py`
- **test_a_flush_that_fails_because_the_player_is_gone_drops_the_entry()** (6 connections) — `server/tests/unit/game/player_registry/test_registry.py`
- **test_a_flush_that_fails_when_the_existence_check_also_fails_keeps_retrying()** (6 connections) — `server/tests/unit/game/player_registry/test_registry.py`
- **test_an_idle_ttl_keeps_the_cached_copy_between_units()** (6 connections) — `server/tests/unit/game/player_registry/test_registry.py`
- **test_with_no_idle_ttl_each_unit_reads_what_another_writer_changed()** (6 connections) — `server/tests/unit/game/player_registry/test_registry.py`
- *... and 89 more nodes in this community*

## Relationships

- [PlayerRegistry](PlayerRegistry.md) (24 shared connections)
- [PlayerAggregate](PlayerAggregate.md) (21 shared connections)
- [MovementService](MovementService.md) (20 shared connections)
- [test_container_transfers.py](test_container_transfers.py.md) (12 shared connections)
- [test_player_presence_tracker.py](test_player_presence_tracker.py.md) (10 shared connections)
- [PlayerRowPart](PlayerRowPart.md) (10 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (9 shared connections)
- [test_logout_last_active.py](test_logout_last_active.py.md) (8 shared connections)
- [PlayerQuestsPart](PlayerQuestsPart.md) (7 shared connections)
- [quest_service.py](quest_service.py.md) (6 shared connections)
- [test_item_grant.py](test_item_grant.py.md) (6 shared connections)
- [test_first_exposure.py](test_first_exposure.py.md) (6 shared connections)

## Source Files

- `server/container/bundles/game.py`
- `server/game/instance_state.py`
- `server/game/player_registry/registry.py`
- `server/tests/fixtures/shared/player_registry.py`
- `server/tests/unit/app/test_game_tick_lucidity_drain.py`
- `server/tests/unit/commands/test_logout_last_active.py`
- `server/tests/unit/container/test_registry_residency_wiring.py`
- `server/tests/unit/game/player_registry/fakes.py`
- `server/tests/unit/game/player_registry/test_registry.py`
- `server/tests/unit/realtime/test_tutorial_placement.py`
- `server/tests/unit/services/test_corpse_lifecycle_service.py`

## Audit Trail

- EXTRACTED: 441 (87%)
- INFERRED: 65 (13%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*