# test_magic_service.py

> 38 nodes

## Key Concepts

- **CastingStateManager** (19 connections) — `server/game/magic/casting_state_manager.py`
- **casting_state_manager.py** (11 connections) — `server/game/magic/casting_state_manager.py`
- **test_casting_state_manager.py** (11 connections) — `server/tests/unit/game/magic/test_casting_state_manager.py`
- **_spell()** (8 connections) — `server/tests/unit/game/magic/test_casting_state_manager.py`
- **UUID** (8 connections)
- **.start_casting()** (7 connections) — `server/game/magic/casting_state_manager.py`
- **CastingState** (6 connections) — `server/game/magic/casting_state_manager.py`
- **StartCastingTarget** (5 connections) — `server/game/magic/casting_state_manager.py`
- **.complete_casting()** (4 connections) — `server/game/magic/casting_state_manager.py`
- **.get_casting_state()** (4 connections) — `server/game/magic/casting_state_manager.py`
- **.interrupt_casting()** (4 connections) — `server/game/magic/casting_state_manager.py`
- **test_update_casting_progress_waits_for_initiative()** (4 connections) — `server/tests/unit/game/magic/test_casting_state_manager.py`
- **.get_all_casting_players()** (3 connections) — `server/game/magic/casting_state_manager.py`
- **.is_casting()** (3 connections) — `server/game/magic/casting_state_manager.py`
- **.update_casting_progress()** (3 connections) — `server/game/magic/casting_state_manager.py`
- **test_get_all_casting_players_and_clear()** (3 connections) — `server/tests/unit/game/magic/test_casting_state_manager.py`
- **test_interrupt_casting()** (3 connections) — `server/tests/unit/game/magic/test_casting_state_manager.py`
- **test_start_and_complete_casting()** (3 connections) — `server/tests/unit/game/magic/test_casting_state_manager.py`
- **test_start_casting_twice_raises()** (3 connections) — `server/tests/unit/game/magic/test_casting_state_manager.py`
- **test_update_casting_progress_completes()** (3 connections) — `server/tests/unit/game/magic/test_casting_state_manager.py`
- **.clear_all()** (2 connections) — `server/game/magic/casting_state_manager.py`
- **.__init__()** (2 connections) — `server/game/magic/casting_state_manager.py`
- **Any** (1 connections)
- **SimpleNamespace** (1 connections)
- **Casting state manager for tracking active spell castings. This module manages…** (1 connections) — `server/game/magic/casting_state_manager.py`
- *... and 13 more nodes in this community*

## Relationships

- [player_service.py](player_service.py.md) (3 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (2 shared connections)
- [ValueError](ValueError.md) (1 shared connections)
- [MagicService](MagicService.md) (1 shared connections)

## Source Files

- `server/game/magic/casting_state_manager.py`
- `server/tests/unit/game/magic/test_casting_state_manager.py`

## Audit Trail

- EXTRACTED: 70 (99%)
- INFERRED: 1 (1%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*