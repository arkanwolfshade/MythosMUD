# SpellTargetingService

> 22 nodes

## Key Concepts

- **SpellTargetingService** (24 connections) — `server/game/magic/spell_targeting.py`
- **spell_targeting.py** (17 connections) — `server/game/magic/spell_targeting.py`
- **.resolve_spell_target()** (9 connections) — `server/game/magic/spell_targeting.py`
- **UUID** (8 connections)
- **._get_player()** (7 connections) — `server/game/magic/spell_targeting.py`
- **._match_combat_opponent()** (7 connections) — `server/game/magic/spell_targeting.py`
- **._get_combat_target()** (6 connections) — `server/game/magic/spell_targeting.py`
- **._resolve_area_target()** (6 connections) — `server/game/magic/spell_targeting.py`
- **._resolve_entity_target()** (6 connections) — `server/game/magic/spell_targeting.py`
- **._resolve_self_target()** (6 connections) — `server/game/magic/spell_targeting.py`
- **TargetMatch** (6 connections)
- **Spell** (2 connections)
- **CombatParticipant** (1 connections)
- **Spell targeting service for resolving spell targets. This module handles target…** (1 connections) — `server/game/magic/spell_targeting.py`
- **Resolve the target for a spell cast. Args: player_id: ID of the player casting…** (1 connections) — `server/game/magic/spell_targeting.py`
- **Get player from persistence.** (1 connections) — `server/game/magic/spell_targeting.py`
- **Build a TargetMatch for a combat opponent, or None if unresolved.** (1 connections) — `server/game/magic/spell_targeting.py`
- **Get the combat target for a player if they are in combat. Args: player_id:…** (1 connections) — `server/game/magic/spell_targeting.py`
- **Service for resolving spell targets. Handles target resolution based on spell…** (1 connections) — `server/game/magic/spell_targeting.py`
- **Resolve self-target spell. Returns (target_match, error_message).** (1 connections) — `server/game/magic/spell_targeting.py`
- **Resolve area/all target spell. Returns (target_match, error_message).** (1 connections) — `server/game/magic/spell_targeting.py`
- **Resolve entity/location target spell with explicit target. Returns…** (1 connections) — `server/game/magic/spell_targeting.py`

## Relationships

- [lifespan_magic.py](lifespan_magic.py.md) (5 shared connections)
- [TargetType](TargetType.md) (4 shared connections)
- [player_service.py](player_service.py.md) (3 shared connections)
- [test_spell_targeting.py](test_spell_targeting.py.md) (3 shared connections)
- [PlayerSnapshot](PlayerSnapshot.md) (3 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (3 shared connections)
- [server/dependencies.py](server-dependencies.py.md) (2 shared connections)
- [CombatService](CombatService.md) (2 shared connections)
- [SpellEffectType](SpellEffectType.md) (2 shared connections)
- [_MagicServiceCore](_MagicServiceCore.md) (1 shared connections)
- [models/combat.py](models-combat.py.md) (1 shared connections)
- [player_snapshot.py](player_snapshot.py.md) (1 shared connections)

## Source Files

- `server/game/magic/spell_targeting.py`

## Audit Trail

- EXTRACTED: 66 (92%)
- INFERRED: 6 (8%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*