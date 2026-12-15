# _CombatServiceDeps

> 24 nodes

## Key Concepts

- **_CombatServiceDeps** (9 connections) — `server/services/combat_death_handler.py`
- **_ConnectionManagerLike** (5 connections) — `server/services/combat_death_handler.py`
- **_NPCCombatIntegrationLike** (4 connections) — `server/services/combat_death_handler.py`
- **.get_original_string_id()** (4 connections) — `server/services/combat_death_handler.py`
- **.__init__()** (3 connections) — `server/services/combat_death_handler.py`
- **.remove_participant()** (3 connections) — `server/services/combat_death_handler.py`
- **Protocol** (3 connections)
- **UUID** (3 connections)
- **.get_npc_combat_integration_service()** (2 connections) — `server/services/combat_death_handler.py`
- **.publish_npc_died_event_to_nats()** (2 connections) — `server/services/combat_death_handler.py`
- **.publish_player_died_event_to_nats()** (2 connections) — `server/services/combat_death_handler.py`
- **.publish_player_mortally_wounded_event_to_nats()** (2 connections) — `server/services/combat_death_handler.py`
- **.canonical_room_id()** (2 connections) — `server/services/combat_death_handler.py`
- **Connection manager surface used for room subscriber diagnostics.** (1 connections) — `server/services/combat_death_handler.py`
- **Return canonical room id when available.** (1 connections) — `server/services/combat_death_handler.py`
- **UUID mapping surface used to resolve NPC string ids.** (1 connections) — `server/services/combat_death_handler.py`
- **Return original NPC id when mapping exists.** (1 connections) — `server/services/combat_death_handler.py`
- **Minimal CombatService surface required by CombatDeathHandler.** (1 connections) — `server/services/combat_death_handler.py`
- **Return NPC combat integration service when available.** (1 connections) — `server/services/combat_death_handler.py`
- **Publish NPCDiedEvent to NATS.** (1 connections) — `server/services/combat_death_handler.py`
- **Publish PlayerDiedEvent to NATS (#634).** (1 connections) — `server/services/combat_death_handler.py`
- **Publish PlayerMortallyWoundedEvent to NATS (#634).** (1 connections) — `server/services/combat_death_handler.py`
- **Drop a player from a combat; ends it only if no able player is left (#833,…** (1 connections) — `server/services/combat_death_handler.py`
- **Initialize the death handler. Args: combat_service: Reference to the parent…** (1 connections) — `server/services/combat_death_handler.py`

## Relationships

- [enhanced_logging_config.py](enhanced_logging_config.py.md) (4 shared connections)
- [CombatDeathHandler](CombatDeathHandler.md) (3 shared connections)

## Source Files

- `server/services/combat_death_handler.py`

## Audit Trail

- EXTRACTED: 30 (97%)
- INFERRED: 1 (3%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*