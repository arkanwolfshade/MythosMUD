# SpellEffects

> 50 nodes

## Key Concepts

- **SpellEffects** (64 connections) — `server/game/magic/spell_effects.py`
- **._dispatch_effect()** (14 connections) — `server/game/magic/spell_effects.py`
- **TargetMatch** (14 connections)
- **Spell** (10 connections)
- **UUID** (9 connections)
- **._process_damage()** (8 connections) — `server/game/magic/spell_effects.py`
- **._publish_npc_damage_and_death_events()** (8 connections) — `server/game/magic/spell_effects.py`
- **._process_stat_modify()** (7 connections) — `server/game/magic/spell_effects.py`
- **._process_create_object()** (6 connections) — `server/game/magic/spell_effects.py`
- **._process_damage_to_npc()** (6 connections) — `server/game/magic/spell_effects.py`
- **.process_effect()** (6 connections) — `server/game/magic/spell_effects.py`
- **._process_heal()** (6 connections) — `server/game/magic/spell_effects.py`
- **._process_lucidity_adjust()** (6 connections) — `server/game/magic/spell_effects.py`
- **._process_status_effect()** (6 connections) — `server/game/magic/spell_effects.py`
- **._process_teleport()** (6 connections) — `server/game/magic/spell_effects.py`
- **test_negative_status_effect_blocked_during_grace_period()** (6 connections) — `server/tests/unit/services/test_damage_grace_period.py`
- **test_positive_status_effect_allowed_during_grace_period()** (6 connections) — `server/tests/unit/services/test_damage_grace_period.py`
- **._add_spell_damage_threat_to_combat()** (5 connections) — `server/game/magic/spell_effects.py`
- **._process_corruption_adjust()** (5 connections) — `server/game/magic/spell_effects.py`
- **._spell_player_persistence()** (5 connections) — `server/game/magic/spell_effects.py`
- **test_apply_damage_blocked_during_grace_period()** (5 connections) — `server/tests/unit/services/test_damage_grace_period.py`
- **.movement_service()** (4 connections) — `server/game/magic/spell_effects.py`
- **._process_damage_to_player()** (4 connections) — `server/game/magic/spell_effects.py`
- **._resolve_room_for_npc_spell_publish()** (4 connections) — `server/game/magic/spell_effects.py`
- **test_spell_effects_init_with_repository()** (4 connections) — `server/tests/unit/game/magic/test_spell_effects.py`
- *... and 25 more nodes in this community*

## Relationships

- [lifespan_magic.py](lifespan_magic.py.md) (13 shared connections)
- [test_spell_effects.py](test_spell_effects.py.md) (11 shared connections)
- [TargetMatch](TargetMatch.md) (7 shared connections)
- [player_service.py](player_service.py.md) (6 shared connections)
- [NPCCombatIntegration](NPCCombatIntegration.md) (5 shared connections)
- [test_utility_threat.py](test_utility_threat.py.md) (3 shared connections)
- [is_player_in_login_grace_period](is_player_in_login_grace_period.md) (3 shared connections)
- [lifespan_startup.py](lifespan_startup.py.md) (2 shared connections)
- [LoggedHTTPException](LoggedHTTPException.md) (2 shared connections)
- [MovementService](MovementService.md) (2 shared connections)
- [lucidity_registry](lucidity_registry.md) (2 shared connections)
- [server/dependencies.py](server-dependencies.py.md) (1 shared connections)

## Source Files

- `server/game/magic/spell_effects.py`
- `server/tests/unit/game/magic/test_spell_effects.py`
- `server/tests/unit/services/test_damage_grace_period.py`

## Audit Trail

- EXTRACTED: 136 (86%)
- INFERRED: 23 (14%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*