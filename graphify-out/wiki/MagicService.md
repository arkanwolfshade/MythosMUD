# MagicService

> 42 nodes

## Key Concepts

- **MagicService** (48 connections) — `server/game/magic/magic_service.py`
- **test_magic_service.py** (38 connections) — `server/tests/unit/game/magic/test_magic_service.py`
- **UUID** (27 connections)
- **asyncio** (21 connections)
- **Spell** (14 connections)
- **magic_service()** (12 connections) — `server/tests/unit/game/magic/test_magic_service.py`
- **test_can_cast_spell_unknown_and_materials()** (6 connections) — `server/tests/unit/game/magic/test_magic_service.py`
- **test_cast_spell_material_consume_failure()** (6 connections) — `server/tests/unit/game/magic/test_magic_service.py`
- **test_start_delayed_cast_in_combat()** (6 connections) — `server/tests/unit/game/magic/test_magic_service.py`
- **test_start_delayed_cast_value_error()** (6 connections) — `server/tests/unit/game/magic/test_magic_service.py`
- **test_a_drained_player_cannot_cast()** (5 connections) — `server/tests/unit/game/magic/test_magic_service.py`
- **test_can_cast_spell_paths()** (5 connections) — `server/tests/unit/game/magic/test_magic_service.py`
- **test_cast_spell_delayed()** (5 connections) — `server/tests/unit/game/magic/test_magic_service.py`
- **test_check_casting_progress_completes()** (5 connections) — `server/tests/unit/game/magic/test_magic_service.py`
- **test_complete_casting_via_combat_queue()** (5 connections) — `server/tests/unit/game/magic/test_magic_service.py`
- **test_interrupt_casting_luck_fail()** (5 connections) — `server/tests/unit/game/magic/test_magic_service.py`
- **test_interrupt_casting_luck_pass()** (5 connections) — `server/tests/unit/game/magic/test_magic_service.py`
- **fixture** (5 connections)
- **_build_magic_service()** (4 connections) — `server/tests/unit/game/magic/test_magic_service.py`
- **target_match()** (4 connections) — `server/tests/unit/game/magic/test_magic_service.py`
- **test_cast_spell_instant_success()** (4 connections) — `server/tests/unit/game/magic/test_magic_service.py`
- **test_cast_spell_not_found()** (4 connections) — `server/tests/unit/game/magic/test_magic_service.py`
- **test_cast_spell_roll_failure()** (4 connections) — `server/tests/unit/game/magic/test_magic_service.py`
- **test_check_mp_and_lucidity()** (4 connections) — `server/tests/unit/game/magic/test_magic_service.py`
- **test_get_player_and_normalized_stats()** (4 connections) — `server/tests/unit/game/magic/test_magic_service.py`
- *... and 17 more nodes in this community*

## Relationships

- [MagicCommandHandler](MagicCommandHandler.md) (10 shared connections)
- [lifespan_magic.py](lifespan_magic.py.md) (7 shared connections)
- [lifespan_startup.py](lifespan_startup.py.md) (2 shared connections)
- [player_service.py](player_service.py.md) (2 shared connections)
- [test_spell_materials.py](test_spell_materials.py.md) (2 shared connections)
- [server/dependencies.py](server-dependencies.py.md) (1 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (1 shared connections)
- [_MagicServiceCore](_MagicServiceCore.md) (1 shared connections)
- [CombatParticipant](CombatParticipant.md) (1 shared connections)
- [SpellEffectType](SpellEffectType.md) (1 shared connections)
- [test_magic_service.py](test_magic_service.py.md) (1 shared connections)

## Source Files

- `server/game/magic/magic_service.py`
- `server/tests/unit/game/magic/test_magic_service.py`

## Audit Trail

- EXTRACTED: 126 (76%)
- INFERRED: 39 (24%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*