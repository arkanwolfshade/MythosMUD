# _make_game_config

> 9 nodes

## Key Concepts

- **_make_game_config()** (6 connections) — `server/tests/unit/config/test_config_models.py`
- **test_game_config_grace_period_accepts_override()** (4 connections) — `server/tests/unit/config/test_config_models.py`
- **test_game_config_grace_period_rejects_over_max()** (4 connections) — `server/tests/unit/config/test_config_models.py`
- **test_game_config_grace_period_rejects_zero()** (4 connections) — `server/tests/unit/config/test_config_models.py`
- **parametrize** (3 connections)
- **Construct GameConfig with one grace/countdown field set to `value`, others…** (1 connections) — `server/tests/unit/config/test_config_models.py`
- **#297: each grace/countdown duration is independently retunable.** (1 connections) — `server/tests/unit/config/test_config_models.py`
- **#297: a zero grace/countdown period would silently disable the corresponding…** (1 connections) — `server/tests/unit/config/test_config_models.py`
- **#297: an absurdly large grace/countdown period is rejected, matching the other…** (1 connections) — `server/tests/unit/config/test_config_models.py`

## Relationships

- [test_config_models.py](test_config_models.py.md) (4 shared connections)
- [GameConfig](GameConfig.md) (1 shared connections)

## Source Files

- `server/tests/unit/config/test_config_models.py`

## Audit Trail

- EXTRACTED: 15 (100%)
- INFERRED: 0 (0%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*