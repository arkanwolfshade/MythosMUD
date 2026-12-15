# .process_dict_occupant

> 17 nodes

## Key Concepts

- **.process_dict_occupant()** (7 connections) — `server/realtime/player_event_handlers_utils.py`
- **Any** (7 connections)
- **.add_valid_name_to_lists()** (6 connections) — `server/realtime/player_event_handlers_utils.py`
- **.build_occupants_snapshot_data()** (4 connections) — `server/realtime/player_event_handlers_utils.py`
- **._extract_name_from_occupant()** (4 connections) — `server/realtime/player_event_handlers_utils.py`
- **.extract_occupant_names()** (4 connections) — `server/realtime/player_event_handlers_utils.py`
- **.__init__()** (4 connections) — `server/realtime/player_event_handlers_utils.py`
- **.count_occupants_by_type()** (3 connections) — `server/realtime/player_event_handlers_utils.py`
- **NpcOccupant** (2 connections)
- **NpcDisposition** (1 connections)
- **Extract name from a single occupant entry. Args: occ: Occupant information…** (1 connections) — `server/realtime/player_event_handlers_utils.py`
- **Extract occupant names from occupant information. Args: occupants_info: List of…** (1 connections) — `server/realtime/player_event_handlers_utils.py`
- **Add a valid name to the appropriate lists. Args: name: The name to validate and…** (1 connections) — `server/realtime/player_event_handlers_utils.py`
- **Process a dictionary occupant and add to appropriate lists. Args: occ:…** (1 connections) — `server/realtime/player_event_handlers_utils.py`
- **Build structured occupants data from snapshot. Args: occupants_snapshot: List…** (1 connections) — `server/realtime/player_event_handlers_utils.py`
- **Initialize utility functions. Args: connection_manager: ConnectionManager…** (1 connections) — `server/realtime/player_event_handlers_utils.py`
- **Count NPCs and players in occupants snapshot. Args: occupants_snapshot: List of…** (1 connections) — `server/realtime/player_event_handlers_utils.py`

## Relationships

- [player_event_handlers.py](player_event_handlers.py.md) (8 shared connections)
- [NpcDisposition](NpcDisposition.md) (2 shared connections)
- [PlayerNameExtractor](PlayerNameExtractor.md) (1 shared connections)

## Source Files

- `server/realtime/player_event_handlers_utils.py`

## Audit Trail

- EXTRACTED: 28 (93%)
- INFERRED: 2 (7%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*