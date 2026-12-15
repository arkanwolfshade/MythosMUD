# ._get_player_data_for_client

> 10 nodes

## Key Concepts

- **._get_player_data_for_client()** (8 connections) — `server/realtime/integration/game_state_provider.py`
- **._build_client_player_data()** (6 connections) — `server/realtime/integration/game_state_provider.py`
- **._get_fallback_player_data()** (5 connections) — `server/realtime/integration/game_state_provider.py`
- **._resolve_player_service()** (5 connections) — `server/realtime/integration/game_state_provider.py`
- **_call_dynamic_method()** (3 connections) — `server/realtime/integration/game_state_provider.py`
- **Get fallback player data when PlayerService is unavailable.** (1 connections) — `server/realtime/integration/game_state_provider.py`
- **Get the app's PlayerService, preferring the container over app.state (back-…** (1 connections) — `server/realtime/integration/game_state_provider.py`
- **Convert a player to client-facing schema data via PlayerService (server-…** (1 connections) — `server/realtime/integration/game_state_provider.py`
- **Get complete player data using PlayerService or fallback.** (1 connections) — `server/realtime/integration/game_state_provider.py`
- **Call a dict-returning method by name on an object-typed (duck-typed) value.…** (1 connections) — `server/realtime/integration/game_state_provider.py`

## Relationships

- [UUID](UUID.md) (4 shared connections)
- [GameStateProvider](GameStateProvider.md) (4 shared connections)
- [PlayerSnapshot](PlayerSnapshot.md) (3 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (1 shared connections)
- [.container](container.md) (1 shared connections)
- [TargetMatch](TargetMatch.md) (1 shared connections)

## Source Files

- `server/realtime/integration/game_state_provider.py`

## Audit Trail

- EXTRACTED: 21 (91%)
- INFERRED: 2 (9%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*