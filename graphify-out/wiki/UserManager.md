# UserManager

> 74 nodes

## Key Concepts

- **UserManager** (114 connections) — `server/services/user_manager.py`
- **UUID** (27 connections)
- **._normalize_to_uuid()** (19 connections) — `server/services/user_manager.py`
- **._index_mute()** (8 connections) — `server/services/user_manager.py`
- **.mute_player()** (8 connections) — `server/services/user_manager.py`
- **._new_mute()** (8 connections) — `server/services/user_manager.py`
- **.get_player_mutes()** (7 connections) — `server/services/user_manager.py`
- **.is_admin_sync()** (7 connections) — `server/services/user_manager.py`
- **.mute_global()** (7 connections) — `server/services/user_manager.py`
- **datetime** (7 connections)
- **.can_send_message()** (6 connections) — `server/services/user_manager.py`
- **._cleanup_expired_mutes()** (6 connections) — `server/services/user_manager.py`
- **.is_admin()** (6 connections) — `server/services/user_manager.py`
- **.is_player_muted()** (6 connections) — `server/services/user_manager.py`
- **.mute_channel()** (6 connections) — `server/services/user_manager.py`
- **.add_admin()** (5 connections) — `server/services/user_manager.py`
- **._get_active_channel_mutes()** (5 connections) — `server/services/user_manager.py`
- **._get_active_global_mutes()** (5 connections) — `server/services/user_manager.py`
- **._get_active_player_mutes()** (5 connections) — `server/services/user_manager.py`
- **.is_channel_muted()** (5 connections) — `server/services/user_manager.py`
- **.is_globally_muted()** (5 connections) — `server/services/user_manager.py`
- **.remove_admin()** (5 connections) — `server/services/user_manager.py`
- **._write_admin_status()** (5 connections) — `server/services/user_manager.py`
- **._cleanup_channel_mutes()** (4 connections) — `server/services/user_manager.py`
- **._cleanup_global_mutes()** (4 connections) — `server/services/user_manager.py`
- *... and 49 more nodes in this community*

## Relationships

- [test_user_manager.py](test_user_manager.py.md) (38 shared connections)
- [_FakeMuteRepository](_FakeMuteRepository.md) (9 shared connections)
- [NpcDisposition](NpcDisposition.md) (7 shared connections)
- [NATSMessageBroadcastMixin](NATSMessageBroadcastMixin.md) (4 shared connections)
- [PlayerMute](PlayerMute.md) (3 shared connections)
- [test_registry_row_writers.py](test_registry_row_writers.py.md) (3 shared connections)
- [test_container_bundles.py](test_container_bundles.py.md) (2 shared connections)
- [endpoints.py](endpoints.py.md) (2 shared connections)
- [FollowService](FollowService.md) (2 shared connections)
- [test_player_aliases_and_mutes_db.py](test_player_aliases_and_mutes_db.py.md) (2 shared connections)
- [test_admin_setlucidity_command.py](test_admin_setlucidity_command.py.md) (2 shared connections)
- [test_communication_commands_flows.py](test_communication_commands_flows.py.md) (2 shared connections)

## Source Files

- `server/services/user_manager.py`

## Audit Trail

- EXTRACTED: 174 (76%)
- INFERRED: 55 (24%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*