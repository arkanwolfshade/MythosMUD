# _CastingStateManagerView

> 12 nodes

## Key Concepts

- **_CastingStateManagerView** (5 connections) — `server/command_handler/command_guards.py`
- **Protocol** (5 connections)
- **_CastingStateView** (4 connections) — `server/command_handler/command_guards.py`
- **_PlayerLookup** (4 connections) — `server/command_handler/command_guards.py`
- **_AppStateCommandGuards** (3 connections) — `server/command_handler/command_guards.py`
- **.get_casting_state()** (2 connections) — `server/command_handler/command_guards.py`
- **.is_casting()** (1 connections) — `server/command_handler/command_guards.py`
- **.get_player_by_name()** (1 connections) — `server/command_handler/command_guards.py`
- **Player service surface for name lookup in command guards.** (1 connections) — `server/command_handler/command_guards.py`
- **App state fields used by grace-period and casting command guards.** (1 connections) — `server/command_handler/command_guards.py`
- **Casting state fields read when blocking commands mid-cast.** (1 connections) — `server/command_handler/command_guards.py`
- **Casting manager methods used by command casting guards.** (1 connections) — `server/command_handler/command_guards.py`

## Relationships

- [command_guards.py](command_guards.py.md) (5 shared connections)

## Source Files

- `server/command_handler/command_guards.py`

## Audit Trail

- EXTRACTED: 17 (100%)
- INFERRED: 0 (0%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*