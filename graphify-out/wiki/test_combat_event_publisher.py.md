# test_combat_event_publisher.py

> 168 nodes

## Key Concepts

- **test_combat_event_publisher.py** (54 connections) — `server/tests/unit/services/test_combat_event_publisher.py`
- **CombatEventPublisher** (37 connections) — `server/services/combat_event_publisher.py`
- **combat_event_publisher.py** (31 connections) — `server/services/combat_event_publisher.py`
- **test_combat_npc_disposition.py** (30 connections) — `server/tests/unit/services/test_combat_npc_disposition.py`
- **combat_events.py** (23 connections) — `server/events/combat_events.py`
- **PlayerAttackedEvent** (20 connections) — `server/events/combat_events.py`
- **asyncio** (20 connections)
- **NPCTookDamageEvent** (18 connections) — `server/events/combat_events.py`
- **PlayerDiedEvent** (17 connections) — `server/events/event_types.py`
- **._publish_combat_payload()** (17 connections) — `server/services/combat_event_publisher.py`
- **NPCAttackedEvent** (16 connections) — `server/events/combat_events.py`
- **CombatEndedEvent** (15 connections) — `server/events/combat_events.py`
- **NPCDiedEvent** (14 connections) — `server/events/combat_events.py`
- **CombatStartedEvent** (13 connections) — `server/events/combat_events.py`
- **_CombatPublishJob** (13 connections) — `server/services/combat_event_publisher.py`
- **test_publish_paths_nats_publish_error()** (13 connections) — `server/tests/unit/services/test_combat_event_publisher.py`
- **test_publish_paths_no_nats_service()** (11 connections) — `server/tests/unit/services/test_combat_event_publisher.py`
- **test_publish_paths_not_connected()** (11 connections) — `server/tests/unit/services/test_combat_event_publisher.py`
- **CombatTargetSwitchEvent** (10 connections) — `server/events/combat_events.py`
- **PlayerMortallyWoundedEvent** (9 connections) — `server/events/event_types.py`
- **_Wired** (9 connections) — `server/tests/unit/services/test_combat_npc_disposition.py`
- **_participant()** (9 connections) — `server/tests/unit/services/test_combat_npc_disposition.py`
- **test_combat_death_event_carries_the_npcs_disposition()** (8 connections) — `server/tests/unit/services/test_combat_npc_disposition.py`
- **test_publishers_put_the_npc_disposition_on_the_wire_only_when_known()** (8 connections) — `server/tests/unit/services/test_combat_npc_disposition.py`
- **_event()** (7 connections) — `server/tests/unit/services/test_combat_npc_disposition.py`
- *... and 143 more nodes in this community*

## Relationships

- [MessageCategory](MessageCategory.md) (18 shared connections)
- [test_nats_message_handler.py](test_nats_message_handler.py.md) (15 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (13 shared connections)
- [EventBus](EventBus.md) (13 shared connections)
- [CombatEventHandler](CombatEventHandler.md) (12 shared connections)
- [event_handler.py](event_handler.py.md) (9 shared connections)
- [models/combat.py](models-combat.py.md) (6 shared connections)
- [event_types.py](event_types.py.md) (4 shared connections)
- [NATSSubjectManager](NATSSubjectManager.md) (4 shared connections)
- [NpcDisposition](NpcDisposition.md) (4 shared connections)
- [player_event_handlers.py](player_event_handlers.py.md) (2 shared connections)
- [._bind_event_type](_bind_event_type.md) (2 shared connections)

## Source Files

- `server/events/combat_events.py`
- `server/events/event_types.py`
- `server/npc/combat_integration_protocols.py`
- `server/realtime/event_handler.py`
- `server/services/combat_event_publisher.py`
- `server/tests/unit/services/test_combat_event_publisher.py`
- `server/tests/unit/services/test_combat_npc_disposition.py`

## Audit Trail

- EXTRACTED: 398 (88%)
- INFERRED: 54 (12%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*