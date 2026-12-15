# FakePersistence

> 6 nodes

## Key Concepts

- **FakePersistence** (6 connections) — `server/tests/unit/game/magic/test_spell_effects_status.py`
- **UUID** (4 connections)
- **.add_player_effect()** (3 connections) — `server/tests/unit/game/magic/test_spell_effects_status.py`
- **.get_player_by_id()** (2 connections) — `server/tests/unit/game/magic/test_spell_effects_status.py`
- **.remove_player_effects_by_type()** (2 connections) — `server/tests/unit/game/magic/test_spell_effects_status.py`
- **The effect surface the status-effect spells use, recording each write.** (1 connections) — `server/tests/unit/game/magic/test_spell_effects_status.py`

## Relationships

- [spell_effects_status.py](spell_effects_status.py.md) (2 shared connections)
- [is_player_in_login_grace_period](is_player_in_login_grace_period.md) (2 shared connections)

## Source Files

- `server/tests/unit/game/magic/test_spell_effects_status.py`

## Audit Trail

- EXTRACTED: 10 (91%)
- INFERRED: 1 (9%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*