# test_player_inventory.py

> 10 nodes

## Key Concepts

- **test_player_inventory.py** (12 connections) — `server/tests/unit/game/player_registry/test_player_inventory.py`
- **_part()** (10 connections) — `server/tests/unit/game/player_registry/test_player_inventory.py`
- **test_captured_write_sends_the_inventory_and_clears_the_flags()** (4 connections) — `server/tests/unit/game/player_registry/test_player_inventory.py`
- **test_from_row_reads_carried_from_inventory_and_equipped_from_equipped_json()** (3 connections) — `server/tests/unit/game/player_registry/test_player_inventory.py`
- **test_an_invalid_inventory_is_refused_in_memory()** (2 connections) — `server/tests/unit/game/player_registry/test_player_inventory.py`
- **test_changes_are_synchronous_and_a_no_op_change_is_not_dirty()** (2 connections) — `server/tests/unit/game/player_registry/test_player_inventory.py`
- **test_replace_moves_a_stack_between_carried_and_equipped_in_one_change()** (2 connections) — `server/tests/unit/game/player_registry/test_player_inventory.py`
- **test_rollback_restores_state_and_flags()** (2 connections) — `server/tests/unit/game/player_registry/test_player_inventory.py`
- **test_write_params_cover_every_procedure_argument_and_nothing_else()** (2 connections) — `server/tests/unit/game/player_registry/test_player_inventory.py`
- **Unit tests for the inventory part: parsing, validated synchronous changes,…** (1 connections) — `server/tests/unit/game/player_registry/test_player_inventory.py`

## Relationships

- [PlayerAggregate](PlayerAggregate.md) (5 shared connections)
- [FakeDatabase](FakeDatabase.md) (3 shared connections)
- [PlayerQuestsPart](PlayerQuestsPart.md) (1 shared connections)
- [PlayerRowPart](PlayerRowPart.md) (1 shared connections)

## Source Files

- `server/tests/unit/game/player_registry/test_player_inventory.py`

## Audit Trail

- EXTRACTED: 21 (84%)
- INFERRED: 4 (16%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*