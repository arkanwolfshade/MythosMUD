# PlayerEffectsPart

> 98 nodes

## Key Concepts

- **PlayerEffectsPart** (47 connections) — `server/game/player_registry/player_effects.py`
- **EffectData** (32 connections) — `server/game/player_registry/player_effects.py`
- **test_player_effects.py** (29 connections) — `server/tests/unit/game/player_registry/test_player_effects.py`
- **effect_store.py** (22 connections) — `server/game/effect_store.py`
- **test_effect_store.py** (21 connections) — `server/tests/unit/game/test_effect_store.py`
- **_effect()** (13 connections) — `server/tests/unit/game/player_registry/test_player_effects.py`
- **_rig()** (13 connections) — `server/tests/unit/game/test_effect_store.py`
- **Rig** (12 connections) — `server/tests/unit/app/test_game_tick_status_effects.py`
- **_write_out()** (12 connections) — `server/tests/unit/game/player_registry/test_player_effects.py`
- **clear_instance_scoped_effects()** (11 connections) — `server/game/effect_store.py`
- **._queue()** (8 connections) — `server/game/player_registry/player_effects.py`
- **effect_dict()** (6 connections) — `server/game/effect_store.py`
- **effect_payload()** (6 connections) — `server/game/effect_store.py`
- **.add()** (6 connections) — `server/game/player_registry/player_effects.py`
- **.from_json()** (6 connections) — `server/game/player_registry/player_effects.py`
- **_executed()** (6 connections) — `server/tests/unit/game/test_effect_store.py`
- **UUID** (6 connections)
- **FakePersistence** (5 connections) — `server/tests/unit/app/test_game_tick_status_effects.py`
- **_Recorder** (5 connections) — `server/tests/unit/game/player_registry/test_player_effects.py`
- **.advance_second()** (5 connections) — `server/game/player_registry/player_effects.py`
- **._drop()** (5 connections) — `server/game/player_registry/player_effects.py`
- **.remove()** (5 connections) — `server/game/player_registry/player_effects.py`
- **.set_payload()** (5 connections) — `server/game/player_registry/player_effects.py`
- **_added()** (5 connections) — `server/tests/unit/game/test_effect_store.py`
- **test_clearing_with_a_registry_ends_the_scoped_effects()** (5 connections) — `server/tests/unit/game/test_effect_store.py`
- *... and 73 more nodes in this community*

## Relationships

- [PlayerAggregate](PlayerAggregate.md) (37 shared connections)
- [test_game_tick_status_effects.py](test_game_tick_status_effects.py.md) (7 shared connections)
- [game_tick_status_effects.py](game_tick_status_effects.py.md) (7 shared connections)
- [PlayerEffects](PlayerEffects.md) (7 shared connections)
- [lucidity_registry](lucidity_registry.md) (6 shared connections)
- [LucidityHarness](LucidityHarness.md) (5 shared connections)
- [test_first_exposure.py](test_first_exposure.py.md) (3 shared connections)
- [test_player_presence_tracker.py](test_player_presence_tracker.py.md) (3 shared connections)
- [PlayerRegistry](PlayerRegistry.md) (3 shared connections)
- [services/test_e2e_player_support.py](services-test_e2e_player_support.py.md) (2 shared connections)
- [DatabaseError](DatabaseError.md) (2 shared connections)
- [is_player_in_login_grace_period](is_player_in_login_grace_period.md) (2 shared connections)

## Source Files

- `server/game/effect_store.py`
- `server/game/player_registry/aggregate.py`
- `server/game/player_registry/player_effects.py`
- `server/tests/unit/app/test_game_tick_status_effects.py`
- `server/tests/unit/game/player_registry/test_player_effects.py`
- `server/tests/unit/game/test_effect_store.py`

## Audit Trail

- EXTRACTED: 262 (95%)
- INFERRED: 13 (5%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*