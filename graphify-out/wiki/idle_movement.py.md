# idle_movement.py

> 39 nodes

## Key Concepts

- **idle_movement.py** (20 connections) — `server/npc/idle_movement.py`
- **is_npc_in_combat()** (10 connections) — `server/npc/movement_integration.py`
- **.execute_idle_movement()** (8 connections) — `server/npc/idle_movement.py`
- **._should_idle_move_inner()** (8 connections) — `server/npc/idle_movement.py`
- **_npc_id_str()** (7 connections) — `server/npc/idle_movement.py`
- **.select_exit()** (6 connections) — `server/npc/idle_movement.py`
- **.__init__()** (5 connections) — `server/models/invite.py`
- **.should_idle_move()** (5 connections) — `server/npc/idle_movement.py`
- **.is_alive()** (5 connections) — `server/npc/npc_base.py`
- **.is_active()** (4 connections) — `server/models/game.py`
- **._is_npc_in_combat()** (4 connections) — `server/npc/idle_movement.py`
- **_npc_alive_and_active()** (4 connections) — `server/npc/idle_movement.py`
- **_passes_movement_probability()** (4 connections) — `server/npc/idle_movement.py`
- **._is_npc_in_combat()** (4 connections) — `server/npc/movement_integration.py`
- **_cfg_bool()** (3 connections) — `server/npc/idle_movement.py`
- **.get_valid_exits()** (3 connections) — `server/npc/idle_movement.py`
- **._select_weighted_exit()** (3 connections) — `server/npc/idle_movement.py`
- **test_is_npc_in_combat_fails_closed_on_lookup_error()** (3 connections) — `server/tests/unit/npc/test_idle_movement_combat_gate.py`
- **test_is_npc_in_combat_false_without_combat_service()** (3 connections) — `server/tests/unit/npc/test_idle_movement_combat_gate.py`
- **_cfg_float()** (2 connections) — `server/npc/idle_movement.py`
- **_resolve_spawn_room()** (2 connections) — `server/npc/idle_movement.py`
- **Any** (1 connections)
- **setter** (1 connections)
- **Check if the status effect is still active.** (1 connections) — `server/models/game.py`
- **Initialize Invite with defaults.** (1 connections) — `server/models/invite.py`
- *... and 14 more nodes in this community*

## Relationships

- [IdleMovementHandler](IdleMovementHandler.md) (13 shared connections)
- [NPCMovementIntegration](NPCMovementIntegration.md) (5 shared connections)
- [CombatService](CombatService.md) (4 shared connections)
- [NPCBase](NPCBase.md) (3 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (3 shared connections)
- [StatusEffect](StatusEffect.md) (1 shared connections)
- [Invite](Invite.md) (1 shared connections)
- [object](object.md) (1 shared connections)
- [AsyncPersistenceLayer](AsyncPersistenceLayer.md) (1 shared connections)
- [EventBus](EventBus.md) (1 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (1 shared connections)
- [event_types.py](event_types.py.md) (1 shared connections)

## Source Files

- `server/models/game.py`
- `server/models/invite.py`
- `server/npc/idle_movement.py`
- `server/npc/movement_integration.py`
- `server/npc/npc_base.py`
- `server/tests/unit/npc/test_idle_movement_combat_gate.py`

## Audit Trail

- EXTRACTED: 79 (95%)
- INFERRED: 4 (5%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*