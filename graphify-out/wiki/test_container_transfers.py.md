# test_container_transfers.py

> 79 nodes

## Key Concepts

- **test_container_transfers.py** (42 connections) — `server/tests/unit/services/test_container_transfers.py`
- **test_instance_state.py** (37 connections) — `server/tests/unit/game/test_instance_state.py`
- **_world()** (31 connections) — `server/tests/unit/game/test_instance_state.py`
- **instance_state.py** (24 connections) — `server/game/instance_state.py`
- **_stack()** (20 connections) — `server/tests/unit/services/test_container_transfers.py`
- **MonkeyPatch** (19 connections)
- **restart_instance_run()** (13 connections) — `server/game/instance_state.py`
- **strip_instance_bound_items()** (13 connections) — `server/game/instance_state.py`
- **_World** (11 connections) — `server/tests/unit/services/test_container_transfers.py`
- **_names()** (11 connections) — `server/tests/unit/services/test_container_transfers.py`
- **clear_lost_instance_items()** (10 connections) — `server/game/instance_state.py`
- **_reset_dp_and_lucidity()** (10 connections) — `server/game/instance_state.py`
- **ActionRejectedError** (8 connections) — `server/exceptions.py`
- **_Quests** (7 connections) — `server/tests/unit/game/test_instance_state.py`
- **_stack()** (7 connections) — `server/tests/unit/game/test_instance_state.py`
- **test_reset_dp_and_lucidity_restores_full_dp_and_the_starting_lucidity_in_the_registry()** (7 connections) — `server/tests/unit/game/test_instance_state.py`
- **_ref()** (7 connections) — `server/tests/unit/services/test_container_transfers.py`
- **test_get_keeps_everything_else_the_player_carries()** (7 connections) — `server/tests/unit/services/test_container_transfers.py`
- **_committed()** (6 connections) — `server/tests/unit/game/test_instance_state.py`
- **_player()** (6 connections) — `server/tests/unit/game/test_instance_state.py`
- **test_clearing_lost_instance_items_mirrors_the_commit_onto_the_connections_copy()** (6 connections) — `server/tests/unit/game/test_instance_state.py`
- **test_a_failed_commit_leaves_the_player_as_they_were()** (6 connections) — `server/tests/unit/services/test_container_transfers.py`
- **test_a_second_transfer_in_one_session_is_not_mistaken_for_a_duplicate()** (6 connections) — `server/tests/unit/services/test_container_transfers.py`
- **test_a_stack_taken_from_a_container_is_carried_in_general_inventory()** (6 connections) — `server/tests/unit/services/test_container_transfers.py`
- **test_put_moves_the_stack_out_of_the_player_and_into_the_container_in_one_commit()** (6 connections) — `server/tests/unit/services/test_container_transfers.py`
- *... and 54 more nodes in this community*

## Relationships

- [PlayerAggregate](PlayerAggregate.md) (15 shared connections)
- [FakeDatabase](FakeDatabase.md) (12 shared connections)
- [PlayerRegistry](PlayerRegistry.md) (9 shared connections)
- [test_player_presence_tracker.py](test_player_presence_tracker.py.md) (8 shared connections)
- [InventoryService](InventoryService.md) (7 shared connections)
- [PlayerSnapshot](PlayerSnapshot.md) (7 shared connections)
- [player_snapshot.py](player_snapshot.py.md) (6 shared connections)
- [test_first_exposure.py](test_first_exposure.py.md) (5 shared connections)
- [DatabaseError](DatabaseError.md) (3 shared connections)
- [ValidationError](ValidationError.md) (3 shared connections)
- [PlayerRespawnService](PlayerRespawnService.md) (3 shared connections)
- [ContainerServiceError](ContainerServiceError.md) (2 shared connections)

## Source Files

- `server/exceptions.py`
- `server/game/instance_state.py`
- `server/tests/unit/game/test_instance_state.py`
- `server/tests/unit/services/test_container_transfers.py`

## Audit Trail

- EXTRACTED: 263 (91%)
- INFERRED: 27 (9%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*