# test_combat_npc_disengage.py

> 22 nodes

## Key Concepts

- **test_combat_npc_disengage.py** (37 connections) — `server/tests/unit/services/test_combat_npc_disengage.py`
- **_npc()** (15 connections) — `server/tests/unit/services/test_combat_npc_disengage.py`
- **disengage_ratio()** (9 connections) — `server/services/combat_npc_disengage.py`
- **test_a_healthy_target_still_gets_attacked()** (9 connections) — `server/tests/unit/services/test_combat_npc_disengage.py`
- **test_a_hurt_enough_target_makes_the_npc_break_off_instead_of_attacking()** (9 connections) — `server/tests/unit/services/test_combat_npc_disengage.py`
- **should_disengage()** (8 connections) — `server/services/combat_npc_disengage.py`
- **_target()** (7 connections) — `server/tests/unit/services/test_combat_npc_disengage.py`
- **_resolve_to()** (5 connections) — `server/tests/unit/services/test_combat_npc_disengage.py`
- **test_the_npc_disengages_once_the_target_is_at_or_below_the_ratio()** (5 connections) — `server/tests/unit/services/test_combat_npc_disengage.py`
- **AttackRecorder** (4 connections) — `server/tests/unit/services/test_combat_npc_disengage.py`
- **test_a_target_with_no_max_dp_never_triggers_a_disengage()** (4 connections) — `server/tests/unit/services/test_combat_npc_disengage.py`
- **test_an_npc_without_the_setting_never_disengages()** (4 connections) — `server/tests/unit/services/test_combat_npc_disengage.py`
- **_turn()** (4 connections) — `server/tests/unit/services/test_combat_npc_disengage.py`
- **CombatParticipant** (4 connections)
- **MonkeyPatch** (4 connections)
- **test_ratio_accepts_a_fraction_up_to_one()** (3 connections) — `server/tests/unit/services/test_combat_npc_disengage.py`
- **test_ratio_is_none_without_config_or_with_an_unusable_value()** (3 connections) — `server/tests/unit/services/test_combat_npc_disengage.py`
- **fixture** (1 connections)
- **parametrize** (1 connections)
- **The NPC's configured disengage fraction, or None when absent or not a number in…** (1 connections) — `server/services/combat_npc_disengage.py`
- **True when the NPC has a disengage ratio and its target's DP is at or below that…** (1 connections) — `server/services/combat_npc_disengage.py`
- **Unit tests for NPC disengage: an NPC with disengage_at_target_dp_ratio breaks…** (1 connections) — `server/tests/unit/services/test_combat_npc_disengage.py`

## Relationships

- [_combat](_combat.md) (24 shared connections)
- [disengage](disengage.md) (7 shared connections)
- [FakeCombatService](FakeCombatService.md) (3 shared connections)
- [test_first_exposure_migration.py](test_first_exposure_migration.py.md) (2 shared connections)
- [CombatService](CombatService.md) (1 shared connections)
- [NpcDisposition](NpcDisposition.md) (1 shared connections)
- [models/combat.py](models-combat.py.md) (1 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (1 shared connections)
- [combat_turn_participant_actions.py](combat_turn_participant_actions.py.md) (1 shared connections)

## Source Files

- `server/services/combat_npc_disengage.py`
- `server/tests/unit/services/test_combat_npc_disengage.py`

## Audit Trail

- EXTRACTED: 90 (100%)
- INFERRED: 0 (0%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*