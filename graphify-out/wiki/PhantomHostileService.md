# PhantomHostileService

> 24 nodes

## Key Concepts

- **PhantomHostileService** (11 connections) — `server/services/phantom_hostile_service.py`
- **PhantomData** (6 connections) — `server/services/phantom_hostile_service.py`
- **UUID** (6 connections)
- **.create_phantom_hostile_data()** (5 connections) — `server/services/phantom_hostile_service.py`
- **.find_phantom_by_name_in_room()** (5 connections) — `server/services/phantom_hostile_service.py`
- **.get_active_phantoms()** (4 connections) — `server/services/phantom_hostile_service.py`
- **.clear_all_phantoms()** (3 connections) — `server/services/phantom_hostile_service.py`
- **.generate_phantom_name()** (3 connections) — `server/services/phantom_hostile_service.py`
- **.get_phantom_data()** (3 connections) — `server/services/phantom_hostile_service.py`
- **.remove_phantom()** (3 connections) — `server/services/phantom_hostile_service.py`
- **.__init__()** (2 connections) — `server/services/phantom_hostile_service.py`
- **.should_spawn_phantom_hostile()** (2 connections) — `server/services/phantom_hostile_service.py`
- **TypedDict** (1 connections)
- **Return the full data dict for one phantom, or None if it's gone (#625).** (1 connections) — `server/services/phantom_hostile_service.py`
- **Find one of the player's active phantoms by (case-insensitive) name, scoped to…** (1 connections) — `server/services/phantom_hostile_service.py`
- **Remove a phantom hostile from tracking. Args: player_id: Player UUID…** (1 connections) — `server/services/phantom_hostile_service.py`
- **Get list of active phantom IDs for a player. Args: player_id: Player UUID (or…** (1 connections) — `server/services/phantom_hostile_service.py`
- **Clear all phantom hostiles for a player. Args: player_id: Player UUID** (1 connections) — `server/services/phantom_hostile_service.py`
- **Data describing one active phantom hostile (#625).** (1 connections) — `server/services/phantom_hostile_service.py`
- **Service for managing phantom hostile spawns for hallucinations. NOTE: This is a…** (1 connections) — `server/services/phantom_hostile_service.py`
- **Initialize the phantom hostile service.** (1 connections) — `server/services/phantom_hostile_service.py`
- **Check if a phantom hostile should spawn based on tier. Args: tier: Current…** (1 connections) — `server/services/phantom_hostile_service.py`
- **Generate a random phantom hostile name. Returns: Random phantom hostile name** (1 connections) — `server/services/phantom_hostile_service.py`
- **Create phantom hostile data structure. Args: player_id: Player UUID who will…** (1 connections) — `server/services/phantom_hostile_service.py`

## Relationships

- [enhanced_logging_config.py](enhanced_logging_config.py.md) (3 shared connections)

## Source Files

- `server/services/phantom_hostile_service.py`

## Audit Trail

- EXTRACTED: 34 (100%)
- INFERRED: 0 (0%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*