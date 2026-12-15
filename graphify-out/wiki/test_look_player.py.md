# test_look_player.py

> 119 nodes

## Key Concepts

- **test_look_player.py** (37 connections) — `server/tests/unit/commands/test_look_player.py`
- **look_player.py** (30 connections) — `server/commands/look_player.py`
- **test_login_grace_period_visual_indicator.py** (28 connections) — `server/tests/unit/realtime/test_login_grace_period_visual_indicator.py`
- **_format_player_look_display()** (21 connections) — `server/commands/look_player.py`
- **_select_target_player()** (17 connections) — `server/commands/look_player.py`
- **_handle_player_look()** (14 connections) — `server/commands/look_player.py`
- **_get_players_in_room()** (13 connections) — `server/commands/look_player.py`
- **_try_lookup_player_implicit()** (13 connections) — `server/commands/look_player.py`
- **asyncio** (13 connections)
- **test_visual_indicator.py** (13 connections) — `server/tests/unit/realtime/test_visual_indicator.py`
- **test_look_player_helpers.py** (12 connections) — `server/tests/unit/commands/test_look_player_helpers.py`
- **Any** (10 connections)
- **_find_matching_players()** (9 connections) — `server/commands/look_player.py`
- **asyncio** (8 connections)
- **_target_lcd()** (7 connections) — `server/commands/look_player.py`
- **test_both_linkdead_and_warded_indicators()** (7 connections) — `server/tests/unit/realtime/test_login_grace_period_visual_indicator.py`
- **_apply_grace_period_labels()** (6 connections) — `server/commands/look_player.py`
- **test_warded_indicator_in_player_occupant_processor()** (6 connections) — `server/tests/unit/realtime/test_login_grace_period_visual_indicator.py`
- **_player_id_uuid()** (5 connections) — `server/commands/look_player.py`
- **test_warded_indicator_in_look_player()** (5 connections) — `server/tests/unit/realtime/test_login_grace_period_visual_indicator.py`
- **test_warded_indicator_in_look_room()** (5 connections) — `server/tests/unit/realtime/test_login_grace_period_visual_indicator.py`
- **test_warded_indicator_in_websocket_room_updates()** (5 connections) — `server/tests/unit/realtime/test_login_grace_period_visual_indicator.py`
- **test_warded_indicator_not_shown_for_reconnections()** (5 connections) — `server/tests/unit/realtime/test_login_grace_period_visual_indicator.py`
- **_normalize_room_player_ids()** (4 connections) — `server/commands/look_player.py`
- **_resolve_room_player()** (4 connections) — `server/commands/look_player.py`
- *... and 94 more nodes in this community*

## Relationships

- [is_player_in_login_grace_period](is_player_in_login_grace_period.md) (16 shared connections)
- [test_player_occupant_processor.py](test_player_occupant_processor.py.md) (9 shared connections)
- [get_hallucinated_exits](get_hallucinated_exits.md) (5 shared connections)
- [look_command.py](look_command.py.md) (5 shared connections)
- [test_look_room.py](test_look_room.py.md) (5 shared connections)
- [test_rest_and_grace_period.py](test_rest_and_grace_period.py.md) (4 shared connections)
- [PlayerNameExtractor](PlayerNameExtractor.md) (4 shared connections)
- [PlayerRepositoryProtocol](PlayerRepositoryProtocol.md) (3 shared connections)
- [CorruptionTier](CorruptionTier.md) (3 shared connections)
- [AttributeError](AttributeError.md) (3 shared connections)
- [PlayerSnapshot](PlayerSnapshot.md) (2 shared connections)
- [test_player_disconnect_handlers.py](test_player_disconnect_handlers.py.md) (2 shared connections)

## Source Files

- `server/commands/look_player.py`
- `server/tests/unit/commands/test_look_player.py`
- `server/tests/unit/commands/test_look_player_helpers.py`
- `server/tests/unit/realtime/test_login_grace_period_visual_indicator.py`
- `server/tests/unit/realtime/test_visual_indicator.py`

## Audit Trail

- EXTRACTED: 269 (97%)
- INFERRED: 7 (3%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*