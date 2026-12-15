# CombatDeathHandler

> 27 nodes

## Key Concepts

- **CombatDeathHandler** (23 connections) — `server/services/combat_death_handler.py`
- **._create_corpse_on_death()** (9 connections) — `server/services/combat_death_handler.py`
- **._handle_npc_death()** (8 connections) — `server/services/combat_death_handler.py`
- **._handle_player_death_events()** (7 connections) — `server/services/combat_death_handler.py`
- **CombatInstance** (7 connections)
- **.handle_target_state_changes()** (6 connections) — `server/services/combat_death_handler.py`
- **._publish_npc_death_event()** (6 connections) — `server/services/combat_death_handler.py`
- **._resolve_original_npc_id()** (6 connections) — `server/services/combat_death_handler.py`
- **CombatParticipant** (6 connections)
- **._log_room_subscribers_before_npc_death()** (5 connections) — `server/services/combat_death_handler.py`
- **._resolve_connection_manager_for_corpse_creation()** (5 connections) — `server/services/combat_death_handler.py`
- **.publish_npc_died_event_to_nats()** (3 connections) — `server/services/combat_service.py`
- **.publish_player_mortally_wounded_event_to_nats()** (3 connections) — `server/services/combat_service.py`
- **NPCDiedEvent** (2 connections)
- **PlayerMortallyWoundedEvent** (2 connections)
- **Create corpse container when player dies.** (1 connections) — `server/services/combat_death_handler.py`
- **Best-effort connection diagnostics before publishing NPC death event.** (1 connections) — `server/services/combat_death_handler.py`
- **Resolve UUID participant id to canonical NPC string id when mapping exists.** (1 connections) — `server/services/combat_death_handler.py`
- **Publish NPC death event to NATS when combat publisher is available.** (1 connections) — `server/services/combat_death_handler.py`
- **Handle NPC death event publishing and ID resolution.** (1 connections) — `server/services/combat_death_handler.py`
- **Handle mortally wounded and death state changes for target. Args: target:…** (1 connections) — `server/services/combat_death_handler.py`
- **Handle NPC death event publishing and ID resolution. Args: target: NPC…** (1 connections) — `server/services/combat_death_handler.py`
- **Handles combat death events and state changes.** (1 connections) — `server/services/combat_death_handler.py`
- **Return connection manager from CombatService getter when exposed.** (1 connections) — `server/services/combat_death_handler.py`
- **Handle player death events including mortally wounded, death, and corpse…** (1 connections) — `server/services/combat_death_handler.py`
- *... and 2 more nodes in this community*

## Relationships

- [CombatService](CombatService.md) (4 shared connections)
- [_CombatServiceDeps](_CombatServiceDeps.md) (3 shared connections)
- [test_corpse_lifecycle_decay.py](test_corpse_lifecycle_decay.py.md) (3 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (2 shared connections)
- [test_combat_death_handler.py](test_combat_death_handler.py.md) (2 shared connections)
- [test_combat_event_publisher.py](test_combat_event_publisher.py.md) (2 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (2 shared connections)
- [test_lifespan_event_subscriptions.py](test_lifespan_event_subscriptions.py.md) (1 shared connections)
- [MythosTickScheduler](MythosTickScheduler.md) (1 shared connections)
- [AsyncPersistenceLayer](AsyncPersistenceLayer.md) (1 shared connections)
- [test_follow_commands_registry.py](test_follow_commands_registry.py.md) (1 shared connections)
- [websocket_helpers.py](websocket_helpers.py.md) (1 shared connections)

## Source Files

- `server/services/combat_death_handler.py`
- `server/services/combat_service.py`

## Audit Trail

- EXTRACTED: 55 (82%)
- INFERRED: 12 (18%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*