# TargetMatch

> 114 nodes

## Key Concepts

- **TargetMatch** (79 connections) — `server/schemas/shared/target_resolution.py`
- **spell_effects_heal.py** (41 connections) — `server/game/magic/spell_effects_heal.py`
- **test_spell_effects_heal.py** (28 connections) — `server/tests/unit/game/magic/test_spell_effects_heal.py`
- **run_heal_effect()** (24 connections) — `server/game/magic/spell_effects_heal.py`
- **spell_effect_types.py** (18 connections) — `server/game/magic/spell_effect_types.py`
- **NpcSpellDamageTarget** (17 connections) — `server/game/magic/spell_effect_types.py`
- **SpellEffectsEngineHealPort** (12 connections) — `server/game/magic/spell_effect_types.py`
- **asyncio** (12 connections)
- **_run_steal_life()** (11 connections) — `server/game/magic/spell_effects_heal.py`
- **_steal_life_apply_target_damage()** (11 connections) — `server/game/magic/spell_effects_heal.py`
- **PlayerPersistenceSpellPort** (10 connections) — `server/game/magic/spell_effect_types.py`
- **_run_standard_heal_after_validation()** (10 connections) — `server/game/magic/spell_effects_heal.py`
- **_steal_life_resolve_target_dp()** (10 connections) — `server/game/magic/spell_effects_heal.py`
- **Protocol** (10 connections)
- **UUID** (10 connections)
- **SpellEffectPlayer** (9 connections) — `server/game/magic/spell_effect_types.py`
- **.player_service()** (9 connections) — `server/game/magic/spell_effect_types.py`
- **_add_healing_threat_if_in_combat()** (9 connections) — `server/game/magic/spell_effects_heal.py`
- **get_npc_instance_for_steal_life()** (9 connections) — `server/game/magic/spell_effects_heal.py`
- **PlayerEffectSpellPort** (8 connections) — `server/game/magic/spell_effect_types.py`
- **_steal_life_publish_npc_events()** (8 connections) — `server/game/magic/spell_effects_heal.py`
- **UUID** (8 connections)
- **_is_heal_other_self_target()** (7 connections) — `server/game/magic/spell_effects_heal.py`
- **_lookup_npc_by_id_or_uuid()** (7 connections) — `server/game/magic/spell_effects_heal.py`
- **_resolve_npc_id_for_event()** (7 connections) — `server/game/magic/spell_effects_heal.py`
- *... and 89 more nodes in this community*

## Relationships

- [SpellEffectType](SpellEffectType.md) (22 shared connections)
- [test_spell_targeting.py](test_spell_targeting.py.md) (19 shared connections)
- [CombatService](CombatService.md) (13 shared connections)
- [combat_service_npc.py](combat_service_npc.py.md) (11 shared connections)
- [run_flee_effect](run_flee_effect.md) (9 shared connections)
- [player_service.py](player_service.py.md) (8 shared connections)
- [SpellEffects](SpellEffects.md) (7 shared connections)
- [test_utility_threat.py](test_utility_threat.py.md) (7 shared connections)
- [test_combat_handler.py](test_combat_handler.py.md) (5 shared connections)
- [spell_effects_status.py](spell_effects_status.py.md) (4 shared connections)
- [is_player_in_login_grace_period](is_player_in_login_grace_period.md) (3 shared connections)
- [spell_effects_internal.py](spell_effects_internal.py.md) (3 shared connections)

## Source Files

- `server/game/magic/spell_effect_types.py`
- `server/game/magic/spell_effects_heal.py`
- `server/schemas/shared/target_resolution.py`
- `server/tests/unit/game/magic/test_spell_effects_heal.py`

## Audit Trail

- EXTRACTED: 300 (82%)
- INFERRED: 66 (18%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*