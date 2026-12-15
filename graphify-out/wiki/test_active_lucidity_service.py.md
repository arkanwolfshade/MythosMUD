# test_active_lucidity_service.py

> 57 nodes

## Key Concepts

- **test_active_lucidity_service.py** (29 connections) — `server/tests/unit/services/test_active_lucidity_service.py`
- **active_lucidity_service.py** (28 connections) — `server/services/active_lucidity_service.py`
- **ActiveLucidityService** (26 connections) — `server/services/active_lucidity_service.py`
- **_harness()** (17 connections) — `server/tests/unit/services/test_active_lucidity_service.py`
- **_service()** (14 connections) — `server/tests/unit/services/test_active_lucidity_service.py`
- **npc_combat_lucidity.py** (14 connections) — `server/services/npc_combat_lucidity.py`
- **UnknownLucidityActionError** (11 connections) — `server/services/active_lucidity_service.py`
- **asyncio** (11 connections)
- **UnknownEncounterCategoryError** (9 connections) — `server/services/active_lucidity_service.py`
- **.apply_encounter_lucidity_loss()** (9 connections) — `server/services/active_lucidity_service.py`
- **.apply_timed_recovery()** (9 connections) — `server/services/active_lucidity_service.py`
- **.perform_recovery_action()** (7 connections) — `server/services/active_lucidity_service.py`
- **LucidityActionError** (6 connections) — `server/services/active_lucidity_service.py`
- **.__init__()** (6 connections) — `server/services/active_lucidity_service.py`
- **test_a_timed_recovery_applies_the_gain_and_starts_the_cooldown_in_one_commit()** (6 connections) — `server/tests/unit/services/test_active_lucidity_service.py`
- **test_an_encounter_costs_by_category_and_how_often_the_archetype_was_met()** (6 connections) — `server/tests/unit/services/test_active_lucidity_service.py`
- **test_an_unknown_recovery_action_is_refused()** (6 connections) — `server/tests/unit/services/test_active_lucidity_service.py`
- **UUID** (6 connections)
- **.get_action_cooldown()** (5 connections) — `server/services/active_lucidity_service.py`
- **_as_uuid()** (5 connections) — `server/services/active_lucidity_service.py`
- **test_a_timed_recovery_during_its_cooldown_changes_nothing()** (5 connections) — `server/tests/unit/services/test_active_lucidity_service.py`
- **test_an_encounter_for_an_unknown_player_is_gone()** (5 connections) — `server/tests/unit/services/test_active_lucidity_service.py`
- **test_an_unknown_category_changes_nothing()** (5 connections) — `server/tests/unit/services/test_active_lucidity_service.py`
- **test_each_recovery_action_uses_its_profile()** (5 connections) — `server/tests/unit/services/test_active_lucidity_service.py`
- **.encounter_delta()** (4 connections) — `server/services/active_lucidity_service.py`
- *... and 32 more nodes in this community*

## Relationships

- [LucidityService](LucidityService.md) (17 shared connections)
- [test_lucidity_recovery_commands.py](test_lucidity_recovery_commands.py.md) (14 shared connections)
- [NPCCombatLucidity](NPCCombatLucidity.md) (9 shared connections)
- [PlayerAggregate](PlayerAggregate.md) (8 shared connections)
- [InventoryService](InventoryService.md) (5 shared connections)
- [test_inventory_use_command.py](test_inventory_use_command.py.md) (4 shared connections)
- [LucidityHarness](LucidityHarness.md) (4 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (4 shared connections)
- [test_scripted_actions.py](test_scripted_actions.py.md) (3 shared connections)
- [PlayerRegistry](PlayerRegistry.md) (3 shared connections)
- [lucidity_registry](lucidity_registry.md) (2 shared connections)
- [CatatoniaObserverProtocol](CatatoniaObserverProtocol.md) (1 shared connections)

## Source Files

- `server/services/active_lucidity_service.py`
- `server/services/npc_combat_lucidity.py`
- `server/tests/unit/services/test_active_lucidity_service.py`

## Audit Trail

- EXTRACTED: 181 (93%)
- INFERRED: 13 (7%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*