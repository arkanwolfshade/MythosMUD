# _ActivePlayersReader

> 5 nodes

## Key Concepts

- **_ActivePlayersReader** (4 connections) — `server/game/player_respawn_wrapper.py`
- **.get_active_players_by_user_id()** (3 connections) — `server/game/player_respawn_wrapper.py`
- **Protocol** (1 connections)
- **The one persistence read the wrapper makes (AsyncPersistenceLayer).** (1 connections) — `server/game/player_respawn_wrapper.py`
- **The user's non-deleted characters.** (1 connections) — `server/game/player_respawn_wrapper.py`

## Relationships

- [player_snapshot.py](player_snapshot.py.md) (1 shared connections)
- [PlayerSnapshot](PlayerSnapshot.md) (1 shared connections)

## Source Files

- `server/game/player_respawn_wrapper.py`

## Audit Trail

- EXTRACTED: 6 (100%)
- INFERRED: 0 (0%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*