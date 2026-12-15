# PlayerCreationService

> 16 nodes

## Key Concepts

- **PlayerCreationService** (13 connections) — `server/game/player_creation_service.py`
- **._build_new_player()** (8 connections) — `server/game/player_creation_service.py`
- **.create_player_with_stats()** (8 connections) — `server/game/player_creation_service.py`
- **.create_player()** (6 connections) — `server/game/player_creation_service.py`
- **._check_character_limit()** (5 connections) — `server/game/player_creation_service.py`
- **UUID** (5 connections)
- **._check_name_available()** (4 connections) — `server/game/player_creation_service.py`
- **.__init__()** (3 connections) — `server/game/player_creation_service.py`
- **Any** (1 connections)
- **Reject character creation once a user has 3 active characters.** (1 connections) — `server/game/player_creation_service.py`
- **Reject character creation if the (case-insensitive) name is already taken.** (1 connections) — `server/game/player_creation_service.py`
- **Build the new player (stats, tutorial placement) ready to save.** (1 connections) — `server/game/player_creation_service.py`
- **Create a new player character with specific stats. Args: name: The player's…** (1 connections) — `server/game/player_creation_service.py`
- **Service for player creation operations.** (1 connections) — `server/game/player_creation_service.py`
- **Initialize with persistence layer and schema converter.** (1 connections) — `server/game/player_creation_service.py`
- **Create a new player character. Args: name: The player's name profession_id: The…** (1 connections) — `server/game/player_creation_service.py`

## Relationships

- [LoggedHTTPException](LoggedHTTPException.md) (4 shared connections)
- [PlayerMpService](PlayerMpService.md) (4 shared connections)
- [UtilityCommandFactory](UtilityCommandFactory.md) (3 shared connections)
- [test_player_creation_tutorial.py](test_player_creation_tutorial.py.md) (2 shared connections)
- [PlayerSnapshot](PlayerSnapshot.md) (2 shared connections)
- [Stats](Stats.md) (2 shared connections)
- [player_service.py](player_service.py.md) (1 shared connections)

## Source Files

- `server/game/player_creation_service.py`

## Audit Trail

- EXTRACTED: 38 (97%)
- INFERRED: 1 (3%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*