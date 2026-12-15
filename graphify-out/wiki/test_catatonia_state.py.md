# test_catatonia_state.py

> 22 nodes

## Key Concepts

- **test_catatonia_state.py** (13 connections) — `server/tests/unit/services/test_catatonia_state.py`
- **player_is_catatonic()** (12 connections) — `server/services/catatonia_state.py`
- **FakePlayers** (9 connections) — `server/tests/unit/services/test_catatonia_state.py`
- **_state()** (8 connections) — `server/tests/unit/services/test_catatonia_state.py`
- **test_the_players_lucidity_is_the_fallback_when_the_catatonia_registry_is_empty()** (8 connections) — `server/tests/unit/services/test_catatonia_state.py`
- **FakeRegistry** (6 connections) — `server/tests/unit/services/test_catatonia_state.py`
- **test_a_missing_catatonia_registry_falls_back_to_the_players_lucidity()** (6 connections) — `server/tests/unit/services/test_catatonia_state.py`
- **test_the_registry_alone_says_catatonic()** (6 connections) — `server/tests/unit/services/test_catatonia_state.py`
- **test_a_failed_lookup_answers_false_rather_than_locking_the_player_out()** (5 connections) — `server/tests/unit/services/test_catatonia_state.py`
- **asyncio** (5 connections)
- **test_no_player_registry_answers_false()** (4 connections) — `server/tests/unit/services/test_catatonia_state.py`
- **.get()** (3 connections) — `server/tests/unit/services/test_catatonia_state.py`
- **_record()** (3 connections) — `server/tests/unit/services/test_catatonia_state.py`
- **SimpleNamespace** (3 connections)
- **UUID** (3 connections)
- **.__init__()** (2 connections) — `server/tests/unit/services/test_catatonia_state.py`
- **.is_catatonic()** (2 connections) — `server/tests/unit/services/test_catatonia_state.py`
- **.__init__()** (1 connections) — `server/tests/unit/services/test_catatonia_state.py`
- **parametrize** (1 connections)
- **True when the catatonia registry or, failing that, the player's lucidity says…** (1 connections) — `server/services/catatonia_state.py`
- **Unit tests for player_is_catatonic: the catatonia registry first, the player's…** (1 connections) — `server/tests/unit/services/test_catatonia_state.py`
- **The player registry's ``get``: the player's lucidity, no such player (None), or…** (1 connections) — `server/tests/unit/services/test_catatonia_state.py`

## Relationships

- [test_command_validation.py](test_command_validation.py.md) (4 shared connections)
- [PlayerAggregate](PlayerAggregate.md) (4 shared connections)
- [test_inventory_use_command.py](test_inventory_use_command.py.md) (2 shared connections)
- [.container](container.md) (1 shared connections)

## Source Files

- `server/services/catatonia_state.py`
- `server/tests/unit/services/test_catatonia_state.py`

## Audit Trail

- EXTRACTED: 56 (98%)
- INFERRED: 1 (2%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*