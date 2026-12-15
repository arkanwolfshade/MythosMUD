# spell_effects_status.py

> 37 nodes

## Key Concepts

- **spell_effects_status.py** (22 connections) — `server/game/magic/spell_effects_status.py`
- **StatusEffectType** (19 connections) — `server/models/game.py`
- **test_spell_effects_status.py** (15 connections) — `server/tests/unit/game/magic/test_spell_effects_status.py`
- **SpellEffectsEngineEffectPort** (12 connections) — `server/game/magic/spell_effect_types.py`
- **_apply_player_status_with_grace_check()** (11 connections) — `server/game/magic/spell_effects_status.py`
- **_apply_status_effect_to_player()** (10 connections) — `server/game/magic/spell_effects_status.py`
- **_handle_player_status_effect()** (10 connections) — `server/game/magic/spell_effects_status.py`
- **run_status_effect()** (10 connections) — `server/game/magic/spell_effects_status.py`
- **_remove_player_status_effect()** (9 connections) — `server/game/magic/spell_effects_status.py`
- **Any** (8 connections)
- **_grace_period_blocks_negative_status_effect()** (7 connections) — `server/game/magic/spell_effects_status.py`
- **test_a_status_effect_is_stored_for_its_duration_in_game_seconds()** (7 connections) — `server/tests/unit/game/magic/test_spell_effects_status.py`
- **_maybe_run_force_flee_effect()** (6 connections) — `server/game/magic/spell_effects_status.py`
- **_parse_status_effect_metadata()** (6 connections) — `server/game/magic/spell_effects_status.py`
- **Spell** (6 connections)
- **TargetMatch** (6 connections)
- **test_removing_a_status_effect_deletes_its_rows()** (5 connections) — `server/tests/unit/game/magic/test_spell_effects_status.py`
- **UUID** (5 connections)
- **_target()** (4 connections) — `server/tests/unit/game/magic/test_spell_effects_status.py`
- **FakeEngine** (3 connections) — `server/tests/unit/game/magic/test_spell_effects_status.py`
- **_spell()** (2 connections) — `server/tests/unit/game/magic/test_spell_effects_status.py`
- **asyncio** (2 connections)
- **FakePlayerService** (1 connections) — `server/tests/unit/game/magic/test_spell_effects_status.py`
- **parametrize** (1 connections)
- **TargetMatch** (1 connections)
- *... and 12 more nodes in this community*

## Relationships

- [lucidity_registry](lucidity_registry.md) (4 shared connections)
- [TargetMatch](TargetMatch.md) (4 shared connections)
- [is_player_in_login_grace_period](is_player_in_login_grace_period.md) (4 shared connections)
- [StatusEffect](StatusEffect.md) (3 shared connections)
- [player_snapshot.py](player_snapshot.py.md) (3 shared connections)
- [player_service.py](player_service.py.md) (2 shared connections)
- [SpellEffectType](SpellEffectType.md) (2 shared connections)
- [FakePersistence](FakePersistence.md) (2 shared connections)
- [server/models/__init__.py](server-models-__init__.py.md) (1 shared connections)
- [test_game_enums.py](test_game_enums.py.md) (1 shared connections)
- [NPCCombatIntegration](NPCCombatIntegration.md) (1 shared connections)
- [MemoryProfiler](MemoryProfiler.md) (1 shared connections)

## Source Files

- `server/game/magic/spell_effect_types.py`
- `server/game/magic/spell_effects_status.py`
- `server/models/game.py`
- `server/tests/unit/game/magic/test_spell_effects_status.py`

## Audit Trail

- EXTRACTED: 111 (95%)
- INFERRED: 6 (5%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*