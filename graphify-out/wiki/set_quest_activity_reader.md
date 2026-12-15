# set_quest_activity_reader

> 6 nodes

## Key Concepts

- **set_quest_activity_reader()** (11 connections) — `server/game/movement_helpers.py`
- **_no_reader()** (4 connections) — `server/tests/unit/game/test_exit_requirements.py`
- **QuestActivityReader** (1 connections)
- **fixture** (1 connections)
- **Wire how exits learn a player's quest progress (startup; tests).** (1 connections) — `server/game/movement_helpers.py`
- **Every test starts with no quest-progress reader wired, and leaves none behind.** (1 connections) — `server/tests/unit/game/test_exit_requirements.py`

## Relationships

- [test_lifespan_event_subscriptions.py](test_lifespan_event_subscriptions.py.md) (3 shared connections)
- [test_exit_requirements.py](test_exit_requirements.py.md) (3 shared connections)
- [test_go_command.py](test_go_command.py.md) (2 shared connections)
- [movement_helpers.py](movement_helpers.py.md) (1 shared connections)

## Source Files

- `server/game/movement_helpers.py`
- `server/tests/unit/game/test_exit_requirements.py`

## Audit Trail

- EXTRACTED: 14 (100%)
- INFERRED: 0 (0%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*