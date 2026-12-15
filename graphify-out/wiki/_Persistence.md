# _Persistence

> 15 nodes

## Key Concepts

- **_Persistence** (8 connections) — `server/services/e2e_player_support.py`
- **_NamedPlayer** (4 connections) — `server/services/e2e_player_support.py`
- **_Rooms** (4 connections) — `server/services/e2e_player_support.py`
- **.__init__()** (4 connections) — `server/services/e2e_player_support.py`
- **.get_bank_container()** (3 connections) — `server/services/e2e_player_support.py`
- **.get_player_by_name()** (3 connections) — `server/services/e2e_player_support.py`
- **.update_container()** (3 connections) — `server/services/e2e_player_support.py`
- **Protocol** (3 connections)
- **.get_containers_by_room_id()** (2 connections) — `server/services/e2e_player_support.py`
- **.player_id()** (1 connections) — `server/services/e2e_player_support.py`
- **The slice of the persistence layer the harness uses: a name lookup, and the…** (1 connections) — `server/services/e2e_player_support.py`
- **The character with this name, or None.** (1 connections) — `server/services/e2e_player_support.py`
- **The character's bank deposit box, or None if they have never opened one.** (1 connections) — `server/services/e2e_player_support.py`
- **Every container in a room.** (1 connections) — `server/services/e2e_player_support.py`
- **Replace a container's items.** (1 connections) — `server/services/e2e_player_support.py`

## Relationships

- [e2e_player_support.py](e2e_player_support.py.md) (3 shared connections)
- [E2ePlayerSupport](E2ePlayerSupport.md) (3 shared connections)
- [TargetType](TargetType.md) (1 shared connections)
- [PlayerRegistry](PlayerRegistry.md) (1 shared connections)

## Source Files

- `server/services/e2e_player_support.py`

## Audit Trail

- EXTRACTED: 24 (100%)
- INFERRED: 0 (0%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*