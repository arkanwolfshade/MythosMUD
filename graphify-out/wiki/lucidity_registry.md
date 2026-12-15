# lucidity_registry

> 70 nodes

## Key Concepts

- **lucidity_registry()** (141 connections) — `server/tests/fixtures/shared/player_registry.py`
- **test_spell_effects_support.py** (38 connections) — `server/tests/unit/game/magic/test_spell_effects_support.py`
- **spell_effects_support.py** (35 connections) — `server/game/magic/spell_effects_support.py`
- **process_stat_modify_effect()** (20 connections) — `server/game/magic/spell_effects_support.py`
- **asyncio** (19 connections)
- **_target()** (16 connections) — `server/tests/unit/game/magic/test_spell_effects_support.py`
- **_cast_at()** (15 connections) — `server/tests/unit/game/magic/test_spell_effects_support.py`
- **_spell()** (14 connections) — `server/tests/unit/game/magic/test_spell_effects_support.py`
- **process_create_object_effect()** (13 connections) — `server/game/magic/spell_effects_support.py`
- **_power_drain()** (13 connections) — `server/tests/unit/game/magic/test_spell_effects_support.py`
- **_apply_mp_modify()** (11 connections) — `server/game/magic/spell_effects_support.py`
- **SimpleNamespace** (10 connections)
- **test_create_object_reports_why_nothing_was_created()** (9 connections) — `server/tests/unit/game/magic/test_spell_effects_support.py`
- **_apply_stat_modify_to_player()** (8 connections) — `server/game/magic/spell_effects_support.py`
- **test_create_object_grants_a_real_item_through_the_registry()** (8 connections) — `server/tests/unit/game/magic/test_spell_effects_support.py`
- **test_process_stat_modify_writes_the_stat_in_one_registry_unit()** (8 connections) — `server/tests/unit/game/magic/test_spell_effects_support.py`
- **_build_stat_modifications()** (7 connections) — `server/game/magic/spell_effects_support.py`
- **_create_object_for_player()** (7 connections) — `server/game/magic/spell_effects_support.py`
- **_create_object_for_room()** (7 connections) — `server/game/magic/spell_effects_support.py`
- **test_a_failed_power_drain_commit_changes_neither_player()** (7 connections) — `server/tests/unit/game/magic/test_spell_effects_support.py`
- **test_power_drain_on_an_unknown_player_fails()** (7 connections) — `server/tests/unit/game/magic/test_spell_effects_support.py`
- **test_power_drain_on_yourself_only_costs_you()** (7 connections) — `server/tests/unit/game/magic/test_spell_effects_support.py`
- **test_power_drain_tells_both_players()** (7 connections) — `server/tests/unit/game/magic/test_spell_effects_support.py`
- **test_process_stat_modify_reports_a_missing_target_and_writes_nothing()** (7 connections) — `server/tests/unit/game/magic/test_spell_effects_support.py`
- **Spell** (7 connections)
- *... and 45 more nodes in this community*

## Relationships

- [PlayerMpService](PlayerMpService.md) (13 shared connections)
- [LucidityHarness](LucidityHarness.md) (12 shared connections)
- [PlayerAggregate](PlayerAggregate.md) (7 shared connections)
- [player_snapshot.py](player_snapshot.py.md) (7 shared connections)
- [AsyncPersistenceLayer](AsyncPersistenceLayer.md) (7 shared connections)
- [PlayerEffectsPart](PlayerEffectsPart.md) (6 shared connections)
- [test_hallucination_services.py](test_hallucination_services.py.md) (6 shared connections)
- [test_passive_lucidity_flux_service.py](test_passive_lucidity_flux_service.py.md) (6 shared connections)
- [test_player_respawn_service.py](test_player_respawn_service.py.md) (6 shared connections)
- [InventoryService](InventoryService.md) (5 shared connections)
- [admin_setstat_command.py](admin_setstat_command.py.md) (5 shared connections)
- [test_container_bundles.py](test_container_bundles.py.md) (5 shared connections)

## Source Files

- `server/game/magic/spell_effects_support.py`
- `server/tests/fixtures/shared/player_registry.py`
- `server/tests/unit/game/magic/test_spell_effects_support.py`

## Audit Trail

- EXTRACTED: 364 (98%)
- INFERRED: 9 (2%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*