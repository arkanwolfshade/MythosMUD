# GameConfig

> 23 nodes

## Key Concepts

- **GameConfig** (25 connections) — `server/config/models/game.py`
- **field_validator** (8 connections)
- **.validate_combat_alert_threshold()** (3 connections) — `server/config/models/game.py`
- **.validate_combat_error_threshold()** (3 connections) — `server/config/models/game.py`
- **.validate_combat_performance_threshold()** (3 connections) — `server/config/models/game.py`
- **.validate_combat_tick_interval()** (3 connections) — `server/config/models/game.py`
- **.validate_combat_timeout()** (3 connections) — `server/config/models/game.py`
- **.validate_combat_xp_multiplier()** (3 connections) — `server/config/models/game.py`
- **.validate_grace_period_seconds()** (3 connections) — `server/config/models/game.py`
- **.validate_max_connections()** (3 connections) — `server/config/models/game.py`
- **test_game_config_tick_rate_rejects_zero()** (3 connections) — `server/tests/unit/config/test_config_models.py`
- **test_the_configured_default_is_five()** (2 connections) — `server/tests/unit/services/test_utility_threat.py`
- **BaseSettings** (1 connections)
- **Game-specific configuration.** (1 connections) — `server/config/models/game.py`
- **Validate max connections is reasonable.** (1 connections) — `server/config/models/game.py`
- **Validate grace/countdown periods are positive and sane (a zero or negative…** (1 connections) — `server/config/models/game.py`
- **Validate combat tick interval.** (1 connections) — `server/config/models/game.py`
- **Validate combat timeout.** (1 connections) — `server/config/models/game.py`
- **Validate combat XP multiplier.** (1 connections) — `server/config/models/game.py`
- **Validate combat alert threshold.** (1 connections) — `server/config/models/game.py`
- **Validate combat performance threshold.** (1 connections) — `server/config/models/game.py`
- **Validate combat error threshold.** (1 connections) — `server/config/models/game.py`
- **Test GameConfig server_tick_rate rejects zero (#622: busy-spins the tick loop…** (1 connections) — `server/tests/unit/config/test_config_models.py`

## Relationships

- [test_game_config_default_tick_rate](test_game_config_default_tick_rate.md) (5 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (4 shared connections)
- [aggro_threat.py](aggro_threat.py.md) (2 shared connections)
- [test_utility_threat.py](test_utility_threat.py.md) (2 shared connections)
- [_make_game_config](_make_game_config.md) (1 shared connections)
- [test_config_models.py](test_config_models.py.md) (1 shared connections)

## Source Files

- `server/config/models/game.py`
- `server/tests/unit/config/test_config_models.py`
- `server/tests/unit/services/test_utility_threat.py`

## Audit Trail

- EXTRACTED: 42 (95%)
- INFERRED: 2 (5%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*