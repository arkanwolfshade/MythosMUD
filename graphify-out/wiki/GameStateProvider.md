# GameStateProvider

> 32 nodes

## Key Concepts

- **GameStateProvider** (46 connections) — `server/realtime/integration/game_state_provider.py`
- **.convert_room_uuids_to_names()** (7 connections) — `server/realtime/integration/game_state_provider.py`
- **._get_player_name_with_grace_periods()** (7 connections) — `server/realtime/integration/game_state_provider.py`
- **._apply_grace_period_suffixes()** (6 connections) — `server/realtime/integration/game_state_provider.py`
- **._convert_player_uuids_to_names()** (6 connections) — `server/realtime/integration/game_state_provider.py`
- **.get_player()** (5 connections) — `server/realtime/integration/game_state_provider.py`
- **._get_room_data_with_conversion()** (5 connections) — `server/realtime/integration/game_state_provider.py`
- **.get_players_batch()** (4 connections) — `server/realtime/integration/game_state_provider.py`
- **._resolve_raw_player_name()** (4 connections) — `server/realtime/integration/game_state_provider.py`
- **.get_npcs_batch()** (3 connections) — `server/realtime/integration/game_state_provider.py`
- **._looks_like_uuid()** (3 connections) — `server/realtime/integration/game_state_provider.py`
- **._npc_display_name()** (3 connections) — `server/realtime/integration/game_state_provider.py`
- **._resolve_user_fallback_name()** (3 connections) — `server/realtime/integration/game_state_provider.py`
- **test_get_player_name_with_grace_periods_falls_back_to_user()** (3 connections) — `server/tests/unit/realtime/integration/test_game_state_provider.py`
- **test_get_player_name_with_grace_periods_no_name_no_user()** (3 connections) — `server/tests/unit/realtime/integration/test_game_state_provider.py`
- **test_get_player_name_with_grace_periods_rejects_uuid_shaped_name()** (3 connections) — `server/tests/unit/realtime/integration/test_game_state_provider.py`
- **Get a player from the persistence layer (async version). Args: player_id: The…** (1 connections) — `server/realtime/integration/game_state_provider.py`
- **Get multiple players from the persistence layer in a single batch operation.…** (1 connections) — `server/realtime/integration/game_state_provider.py`
- **Get NPC names for multiple NPCs in a batch operation. Args: npc_ids: List of…** (1 connections) — `server/realtime/integration/game_state_provider.py`
- **Get the related User's username/display_name, tolerating missing/broken user…** (1 connections) — `server/realtime/integration/game_state_provider.py`
- **Get player_obj.name, falling back to its related User's username/display_name.** (1 connections) — `server/realtime/integration/game_state_provider.py`
- **True if candidate has UUID shape (36 chars, 4 hyphens, hex digits) -- never a…** (1 connections) — `server/realtime/integration/game_state_provider.py`
- **Add "(linkdead)"/"(warded)" suffixes for disconnect/login grace periods, if…** (1 connections) — `server/realtime/integration/game_state_provider.py`
- **Get player name and add grace period indicators if applicable.** (1 connections) — `server/realtime/integration/game_state_provider.py`
- **Convert player UUIDs to names in room_data.** (1 connections) — `server/realtime/integration/game_state_provider.py`
- *... and 7 more nodes in this community*

## Relationships

- [UUID](UUID.md) (17 shared connections)
- [test_game_state_provider.py](test_game_state_provider.py.md) (6 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (4 shared connections)
- [test_game_state_provider_hallucination.py](test_game_state_provider_hallucination.py.md) (4 shared connections)
- [._get_player_data_for_client](_get_player_data_for_client.md) (4 shared connections)
- [_container_with_lucidity](_container_with_lucidity.md) (3 shared connections)
- [is_player_in_login_grace_period](is_player_in_login_grace_period.md) (2 shared connections)
- [PlayerSnapshot](PlayerSnapshot.md) (2 shared connections)
- [fixture](fixture.md) (1 shared connections)
- [test_look_player.py](test_look_player.py.md) (1 shared connections)
- [test_rest_and_grace_period.py](test_rest_and_grace_period.py.md) (1 shared connections)

## Source Files

- `server/realtime/integration/game_state_provider.py`
- `server/tests/unit/realtime/integration/test_game_state_provider.py`

## Audit Trail

- EXTRACTED: 75 (87%)
- INFERRED: 11 (13%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*