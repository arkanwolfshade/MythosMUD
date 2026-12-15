# posture_notify.py

> 49 nodes

## Key Concepts

- **posture_notify.py** (26 connections) — `server/realtime/posture_notify.py`
- **emit_posture_change()** (17 connections) — `server/realtime/posture_notify.py`
- **test_posture_notify.py** (16 connections) — `server/tests/unit/realtime/test_posture_notify.py`
- **format_room_posture_message()** (13 connections) — `server/realtime/posture_notify.py`
- **test_position_commands_helpers.py** (9 connections) — `server/tests/unit/commands/test_position_commands_helpers.py`
- **_PostureConnectionManager** (7 connections) — `server/realtime/posture_notify.py`
- **attach_posture_self_message()** (7 connections) — `server/realtime/posture_notify.py`
- **normalize_posture()** (6 connections) — `server/realtime/posture_notify.py`
- **_send_personal_posture_message()** (6 connections) — `server/realtime/posture_notify.py`
- **_broadcast_room_posture_change()** (4 connections) — `server/realtime/posture_notify.py`
- **UUID** (4 connections)
- **asyncio** (4 connections)
- **.send_personal_message()** (3 connections) — `server/realtime/posture_notify.py`
- **test_format_room_posture_message_lying()** (3 connections) — `server/tests/unit/commands/test_position_commands_helpers.py`
- **test_format_room_posture_message_sitting()** (3 connections) — `server/tests/unit/commands/test_position_commands_helpers.py`
- **test_format_room_posture_message_standing_from_lying()** (3 connections) — `server/tests/unit/commands/test_position_commands_helpers.py`
- **test_format_room_posture_message_standing_from_sitting()** (3 connections) — `server/tests/unit/commands/test_position_commands_helpers.py`
- **test_format_room_posture_message_standing_no_previous()** (3 connections) — `server/tests/unit/commands/test_position_commands_helpers.py`
- **test_format_room_posture_message_unknown()** (3 connections) — `server/tests/unit/commands/test_position_commands_helpers.py`
- **test_attach_posture_self_message_accepts_another_category_and_omits_unknown_previous()** (3 connections) — `server/tests/unit/realtime/test_posture_notify.py`
- **test_attach_posture_self_message_tags_room_movement_by_default()** (3 connections) — `server/tests/unit/realtime/test_posture_notify.py`
- **test_emit_posture_change_attach_only_returns_message()** (3 connections) — `server/tests/unit/realtime/test_posture_notify.py`
- **test_emit_posture_change_broadcasts_room_and_sends_personal()** (3 connections) — `server/tests/unit/realtime/test_posture_notify.py`
- **test_emit_posture_change_no_op_when_unchanged()** (3 connections) — `server/tests/unit/realtime/test_posture_notify.py`
- **test_emit_posture_change_room_only_skips_personal()** (3 connections) — `server/tests/unit/realtime/test_posture_notify.py`
- *... and 24 more nodes in this community*

## Relationships

- [AttributeError](AttributeError.md) (4 shared connections)
- [MessageCategory](MessageCategory.md) (4 shared connections)
- [FollowService](FollowService.md) (3 shared connections)
- [test_room_system_message_categories.py](test_room_system_message_categories.py.md) (3 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (2 shared connections)
- [.state](state.md) (2 shared connections)
- [admin_setstat_command.py](admin_setstat_command.py.md) (1 shared connections)
- [position_commands.py](position_commands.py.md) (1 shared connections)
- [test_rest_command.py](test_rest_command.py.md) (1 shared connections)
- [PlayerRespawnEventHandler](PlayerRespawnEventHandler.md) (1 shared connections)
- [test_message_category_invariants.py](test_message_category_invariants.py.md) (1 shared connections)
- [MovementService](MovementService.md) (1 shared connections)

## Source Files

- `server/realtime/posture_notify.py`
- `server/services/position_messages.py`
- `server/tests/unit/commands/test_position_commands_helpers.py`
- `server/tests/unit/realtime/test_posture_notify.py`

## Audit Trail

- EXTRACTED: 105 (98%)
- INFERRED: 2 (2%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*