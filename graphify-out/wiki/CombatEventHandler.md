# CombatEventHandler

> 47 nodes

## Key Concepts

- **CombatEventHandler** (38 connections) — `server/services/combat_event_handler.py`
- **test_combat_event_handler.py** (19 connections) — `server/tests/unit/services/test_combat_event_handler.py`
- **_participant()** (13 connections) — `server/tests/unit/services/test_combat_event_handler.py`
- **._publish_attack_events()** (9 connections) — `server/services/combat_event_handler.py`
- **asyncio** (9 connections)
- **._publish_npc_attacked_event()** (8 connections) — `server/services/combat_event_handler.py`
- **._publish_npc_took_damage_event()** (8 connections) — `server/services/combat_event_handler.py`
- **._publish_player_attacked_event()** (8 connections) — `server/services/combat_event_handler.py`
- **._resolve_npc_disposition()** (8 connections) — `server/services/combat_event_handler.py`
- **.handle_attack_events_and_xp()** (7 connections) — `server/services/combat_event_handler.py`
- **._resolve_npc_instance()** (5 connections) — `server/services/combat_event_handler.py`
- **._resolve_participant_display_name()** (5 connections) — `server/services/combat_event_handler.py`
- **test_handle_attack_events_and_xp_phantom_target_no_xp()** (5 connections) — `server/tests/unit/services/test_combat_event_handler.py`
- **test_publish_attack_events_skips_phantom_attacker()** (5 connections) — `server/tests/unit/services/test_combat_event_handler.py`
- **test_publish_attack_events_skips_phantom_target()** (5 connections) — `server/tests/unit/services/test_combat_event_handler.py`
- **.award_xp_to_player()** (4 connections) — `server/services/combat_event_handler.py`
- **._calculate_xp_reward()** (4 connections) — `server/services/combat_event_handler.py`
- **.publish_combat_ended_event()** (4 connections) — `server/services/combat_event_handler.py`
- **test_award_xp_to_player()** (4 connections) — `server/tests/unit/services/test_combat_event_handler.py`
- **test_handle_attack_events_and_xp_npc_death()** (4 connections) — `server/tests/unit/services/test_combat_event_handler.py`
- **test_publish_attack_events_no_publisher()** (4 connections) — `server/tests/unit/services/test_combat_event_handler.py`
- **test_publish_attack_events_player_target()** (4 connections) — `server/tests/unit/services/test_combat_event_handler.py`
- **Any** (4 connections)
- **UUID** (4 connections)
- **.__init__()** (3 connections) — `server/services/combat_event_handler.py`
- *... and 22 more nodes in this community*

## Relationships

- [CombatParticipant](CombatParticipant.md) (17 shared connections)
- [test_combat_event_publisher.py](test_combat_event_publisher.py.md) (12 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (3 shared connections)
- [models/combat.py](models-combat.py.md) (3 shared connections)
- [MessageCategory](MessageCategory.md) (2 shared connections)
- [test_nats_message_handler.py](test_nats_message_handler.py.md) (1 shared connections)
- [NpcDisposition](NpcDisposition.md) (1 shared connections)

## Source Files

- `server/services/combat_event_handler.py`
- `server/tests/unit/services/test_combat_event_handler.py`

## Audit Trail

- EXTRACTED: 114 (87%)
- INFERRED: 17 (13%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*