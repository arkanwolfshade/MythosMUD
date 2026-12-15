# UUID

> 23 nodes

## Key Concepts

- **UUID** (18 connections)
- **.send_initial_game_state()** (11 connections) — `server/realtime/integration/game_state_provider.py`
- **Any** (9 connections)
- **._add_grace_period_indicators()** (7 connections) — `server/realtime/integration/game_state_provider.py`
- **._get_quest_log_for_client()** (7 connections) — `server/realtime/integration/game_state_provider.py`
- **._process_occupants_with_grace_periods()** (7 connections) — `server/realtime/integration/game_state_provider.py`
- **._get_following_for_client()** (6 connections) — `server/realtime/integration/game_state_provider.py`
- **._get_login_grace_period_status()** (6 connections) — `server/realtime/integration/game_state_provider.py`
- **._get_lucidity_for_client()** (4 connections) — `server/realtime/integration/game_state_provider.py`
- **.get_room_occupants()** (4 connections) — `server/realtime/integration/game_state_provider.py`
- **.__init__()** (4 connections) — `server/realtime/integration/game_state_provider.py`
- **.get_player_by_id()** (3 connections) — `server/realtime/integration/game_state_provider.py`
- **NpcOccupant** (1 connections)
- **Get list of occupants in a room. Args: room_id: The room ID online_players:…** (1 connections) — `server/realtime/integration/game_state_provider.py`
- **Add grace period indicators to occupant name.** (1 connections) — `server/realtime/integration/game_state_provider.py`
- **Process room occupants and separate into players and NPCs with grace period…** (1 connections) — `server/realtime/integration/game_state_provider.py`
- **Get who this player is following for client title panel: { target_name,…** (1 connections) — `server/realtime/integration/game_state_provider.py`
- **Get login grace period status for player.** (1 connections) — `server/realtime/integration/game_state_provider.py`
- **Get quest log entries for the player (same shape as GET…** (1 connections) — `server/realtime/integration/game_state_provider.py`
- **Look up a player by UUID, returning None if not found.** (1 connections) — `server/realtime/integration/game_state_provider.py`
- **Authoritative (tier, current_lcd) for game_state from the player registry, or…** (1 connections) — `server/realtime/integration/game_state_provider.py`
- **Send initial game_state event to a newly connected player. Args: player_id: The…** (1 connections) — `server/realtime/integration/game_state_provider.py`
- **Initialize the game state provider. Args: room_manager: RoomSubscriptionManager…** (1 connections) — `server/realtime/integration/game_state_provider.py`

## Relationships

- [GameStateProvider](GameStateProvider.md) (17 shared connections)
- [._get_player_data_for_client](_get_player_data_for_client.md) (4 shared connections)
- [is_player_in_login_grace_period](is_player_in_login_grace_period.md) (3 shared connections)
- [.container](container.md) (2 shared connections)
- [_AsyncPersistenceLike](_AsyncPersistenceLike.md) (1 shared connections)
- [test_rest_and_grace_period.py](test_rest_and_grace_period.py.md) (1 shared connections)
- [QuestService](QuestService.md) (1 shared connections)
- [PlayerSnapshot](PlayerSnapshot.md) (1 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (1 shared connections)

## Source Files

- `server/realtime/integration/game_state_provider.py`

## Audit Trail

- EXTRACTED: 61 (95%)
- INFERRED: 3 (5%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*