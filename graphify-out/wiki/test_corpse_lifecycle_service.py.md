# test_corpse_lifecycle_service.py

> 61 nodes

## Key Concepts

- **test_corpse_lifecycle_service.py** (64 connections) — `server/tests/unit/services/test_corpse_lifecycle_service.py`
- **asyncio** (15 connections)
- **ContainerComponent** (15 connections)
- **MonkeyPatch** (15 connections)
- **_stack()** (11 connections) — `server/tests/unit/services/test_corpse_lifecycle_service.py`
- **test_create_corpse_on_death_leaves_the_player_dressed_when_the_corpse_cannot_be_written()** (7 connections) — `server/tests/unit/services/test_corpse_lifecycle_service.py`
- **_worn_container_row()** (7 connections) — `server/tests/unit/services/test_corpse_lifecycle_service.py`
- **test_create_corpse_on_death_keeps_an_unreadable_worn_row_instead_of_deleting_it()** (6 connections) — `server/tests/unit/services/test_corpse_lifecycle_service.py`
- **test_create_corpse_on_death_leaves_a_worn_row_it_did_not_lock()** (6 connections) — `server/tests/unit/services/test_corpse_lifecycle_service.py`
- **test_create_corpse_on_death_nests_worn_container_contents_and_deletes_its_row()** (6 connections) — `server/tests/unit/services/test_corpse_lifecycle_service.py`
- **test_create_corpse_on_death_announces_the_corpse_and_the_emptied_inventory()** (5 connections) — `server/tests/unit/services/test_corpse_lifecycle_service.py`
- **test_create_corpse_on_death_emit_error_does_not_fail_creation()** (5 connections) — `server/tests/unit/services/test_corpse_lifecycle_service.py`
- **test_create_corpse_on_death_ignores_worn_rows_for_other_items_and_non_equipment()** (5 connections) — `server/tests/unit/services/test_corpse_lifecycle_service.py`
- **test_create_corpse_on_death_moves_carried_and_equipped_items_off_the_player_in_one_transaction()** (5 connections) — `server/tests/unit/services/test_corpse_lifecycle_service.py`
- **test_create_corpse_on_death_spills_past_the_slot_limit_onto_extra_corpses()** (5 connections) — `server/tests/unit/services/test_corpse_lifecycle_service.py`
- **test_create_corpse_on_death_player_not_found()** (4 connections) — `server/tests/unit/services/test_corpse_lifecycle_service.py`
- **test_create_corpse_on_death_returns_the_corpse_with_the_new_rows_id()** (4 connections) — `server/tests/unit/services/test_corpse_lifecycle_service.py`
- **test_create_corpse_on_death_without_a_registry_moves_nothing()** (4 connections) — `server/tests/unit/services/test_corpse_lifecycle_service.py`
- **test_can_access_corpse_admin()** (3 connections) — `server/tests/unit/services/test_corpse_lifecycle_service.py`
- **test_can_access_corpse_grace_period_active()** (3 connections) — `server/tests/unit/services/test_corpse_lifecycle_service.py`
- **test_can_access_corpse_grace_period_expired()** (3 connections) — `server/tests/unit/services/test_corpse_lifecycle_service.py`
- **test_can_access_corpse_grace_period_type_error()** (3 connections) — `server/tests/unit/services/test_corpse_lifecycle_service.py`
- **test_can_access_corpse_invalid_grace_period()** (3 connections) — `server/tests/unit/services/test_corpse_lifecycle_service.py`
- **test_can_access_corpse_no_grace_period_start()** (3 connections) — `server/tests/unit/services/test_corpse_lifecycle_service.py`
- **test_can_access_corpse_no_owner()** (3 connections) — `server/tests/unit/services/test_corpse_lifecycle_service.py`
- *... and 36 more nodes in this community*

## Relationships

- [test_corpse_lifecycle_decay.py](test_corpse_lifecycle_decay.py.md) (11 shared connections)
- [_corpse_component](_corpse_component.md) (9 shared connections)
- [PlayerAggregate](PlayerAggregate.md) (4 shared connections)
- [corpse_lifecycle_service.py](corpse_lifecycle_service.py.md) (4 shared connections)
- [FakeDatabase](FakeDatabase.md) (4 shared connections)
- [corpse_service](corpse_service.md) (2 shared connections)
- [PlayerRegistry](PlayerRegistry.md) (1 shared connections)
- [ContainerComponent](ContainerComponent.md) (1 shared connections)
- [ContainerCreateParams](ContainerCreateParams.md) (1 shared connections)

## Source Files

- `server/tests/unit/services/test_corpse_lifecycle_service.py`

## Audit Trail

- EXTRACTED: 148 (97%)
- INFERRED: 4 (3%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*