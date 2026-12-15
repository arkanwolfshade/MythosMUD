# UserManagerProtocol

> 33 nodes

## Key Concepts

- **UserManagerProtocol** (19 connections) — `server/game/chat_moderation.py`
- **Any** (8 connections)
- **PlayerServiceProtocol** (6 connections) — `server/game/chat_moderation.py`
- **.get_user_management_stats()** (3 connections) — `server/game/chat_moderation.py`
- **.get_player_by_id()** (3 connections) — `server/game/chat_moderation.py`
- **.resolve_player_name()** (3 connections) — `server/game/chat_moderation.py`
- **.can_send_message()** (2 connections) — `server/game/chat_moderation.py`
- **.get_player_mutes()** (2 connections) — `server/game/chat_moderation.py`
- **.get_system_stats()** (2 connections) — `server/game/chat_moderation.py`
- **.is_admin()** (2 connections) — `server/game/chat_moderation.py`
- **.is_channel_muted()** (2 connections) — `server/game/chat_moderation.py`
- **.is_player_muted()** (2 connections) — `server/game/chat_moderation.py`
- **.mute_channel()** (2 connections) — `server/game/chat_moderation.py`
- **.mute_player()** (2 connections) — `server/game/chat_moderation.py`
- **.unmute_channel()** (2 connections) — `server/game/chat_moderation.py`
- **.unmute_player()** (2 connections) — `server/game/chat_moderation.py`
- **Protocol** (2 connections)
- **.add_admin()** (1 connections) — `server/game/chat_moderation.py`
- **.mute_global()** (1 connections) — `server/game/chat_moderation.py`
- **.remove_admin()** (1 connections) — `server/game/chat_moderation.py`
- **.unmute_global()** (1 connections) — `server/game/chat_moderation.py`
- **Protocol for player service.** (1 connections) — `server/game/chat_moderation.py`
- **Resolve player name to player object.** (1 connections) — `server/game/chat_moderation.py`
- **Protocol for user manager.** (1 connections) — `server/game/chat_moderation.py`
- **Get user management system statistics.** (1 connections) — `server/game/chat_moderation.py`
- *... and 8 more nodes in this community*

## Relationships

- [test_chat_moderation.py](test_chat_moderation.py.md) (8 shared connections)
- [chat_service.py](chat_service.py.md) (2 shared connections)

## Source Files

- `server/game/chat_moderation.py`

## Audit Trail

- EXTRACTED: 45 (100%)
- INFERRED: 0 (0%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*