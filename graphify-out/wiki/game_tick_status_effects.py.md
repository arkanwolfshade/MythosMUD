# game_tick_status_effects.py

> 172 nodes

## Key Concepts

- **game_tick_status_effects.py** (50 connections) — `server/app/game_tick_status_effects.py`
- **game_tick_processing.py** (49 connections) — `server/app/game_tick_processing.py`
- **game_tick_death.py** (45 connections) — `server/app/game_tick_death.py`
- **test_game_tick_death.py** (41 connections) — `server/tests/unit/app/test_game_tick_death.py`
- **game_tick_protocols.py** (37 connections) — `server/app/game_tick_protocols.py`
- **_TickContainer** (25 connections) — `server/app/game_tick_protocols.py`
- **asyncio** (23 connections)
- **game_tick_loop()** (21 connections) — `server/app/game_tick_processing.py`
- **_app_container()** (17 connections) — `server/app/game_tick_protocols.py`
- **game_tick_catatonia.py** (16 connections) — `server/app/game_tick_catatonia.py`
- **_process_mortally_wounded_player()** (13 connections) — `server/app/game_tick_death.py`
- **_process_session_dp_decay_and_death()** (13 connections) — `server/app/game_tick_death.py`
- **_run_effect_second()** (12 connections) — `server/app/game_tick_status_effects.py`
- **Protocol** (12 connections)
- **EffectSecond** (11 connections) — `server/app/game_tick_protocols.py`
- **process_catatonia_decay()** (11 connections) — `server/app/game_tick_catatonia.py`
- **_process_mp_regeneration()** (11 connections) — `server/app/game_tick_death.py`
- **_process_passive_corruption_flux()** (11 connections) — `server/app/game_tick_death.py`
- **drain_second()** (11 connections) — `server/app/game_tick_lucidity_drain.py`
- **broadcast_tick_event()** (11 connections) — `server/app/game_tick_processing.py`
- **_process_player_status_effects()** (11 connections) — `server/app/game_tick_status_effects.py`
- **process_dp_decay_and_death()** (10 connections) — `server/app/game_tick_death.py`
- **process_combat_tick()** (10 connections) — `server/app/game_tick_processing.py`
- **_process_damage_over_time_effect()** (10 connections) — `server/app/game_tick_status_effects.py`
- **UUID** (10 connections)
- *... and 147 more nodes in this community*

## Relationships

- [test_game_tick_processing.py](test_game_tick_processing.py.md) (31 shared connections)
- [player_snapshot.py](player_snapshot.py.md) (22 shared connections)
- [PlayerAggregate](PlayerAggregate.md) (10 shared connections)
- [is_player_in_login_grace_period](is_player_in_login_grace_period.md) (10 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (9 shared connections)
- [test_game_tick_lucidity_drain.py](test_game_tick_lucidity_drain.py.md) (8 shared connections)
- [test_game_tick_status_effects.py](test_game_tick_status_effects.py.md) (8 shared connections)
- [LucidityService](LucidityService.md) (7 shared connections)
- [PlayerSnapshot](PlayerSnapshot.md) (7 shared connections)
- [PlayerEffectsPart](PlayerEffectsPart.md) (7 shared connections)
- [test_game_tick_catatonia.py](test_game_tick_catatonia.py.md) (6 shared connections)
- [PlayerRegistry](PlayerRegistry.md) (6 shared connections)

## Source Files

- `server/app/game_tick_catatonia.py`
- `server/app/game_tick_death.py`
- `server/app/game_tick_lucidity_drain.py`
- `server/app/game_tick_processing.py`
- `server/app/game_tick_protocols.py`
- `server/app/game_tick_status_effects.py`
- `server/tests/unit/app/test_game_tick_death.py`
- `server/tests/unit/app/test_game_tick_processing.py`
- `server/tests/unit/app/test_game_tick_processing_async.py`

## Audit Trail

- EXTRACTED: 527 (98%)
- INFERRED: 12 (2%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*