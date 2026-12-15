# test_mp_regeneration_service.py

> 33 nodes

## Key Concepts

- **test_mp_regeneration_service.py** (35 connections) — `server/tests/unit/game/magic/test_mp_regeneration_service.py`
- **_service()** (25 connections) — `server/tests/unit/game/magic/test_mp_regeneration_service.py`
- **asyncio** (18 connections)
- **_Reader** (7 connections) — `server/tests/unit/game/magic/test_mp_regeneration_service.py`
- **_mp()** (6 connections) — `server/tests/unit/game/magic/test_mp_regeneration_service.py`
- **test_ticks_write_only_when_a_whole_mp_has_accrued()** (6 connections) — `server/tests/unit/game/magic/test_mp_regeneration_service.py`
- **test_item_prefers_the_magic_service()** (5 connections) — `server/tests/unit/game/magic/test_mp_regeneration_service.py`
- **test_item_restores_mp_capped_at_max()** (4 connections) — `server/tests/unit/game/magic/test_mp_regeneration_service.py`
- **test_meditation_restores_more_than_rest()** (4 connections) — `server/tests/unit/game/magic/test_mp_regeneration_service.py`
- **test_rest_restores_mp_through_the_registry()** (4 connections) — `server/tests/unit/game/magic/test_mp_regeneration_service.py`
- **test_resting_postures_regenerate_faster()** (4 connections) — `server/tests/unit/game/magic/test_mp_regeneration_service.py`
- **test_tick_computes_max_from_power()** (4 connections) — `server/tests/unit/game/magic/test_mp_regeneration_service.py`
- **.get_player_by_id()** (3 connections) — `server/tests/unit/game/magic/test_mp_regeneration_service.py`
- **_restored()** (3 connections) — `server/tests/unit/game/magic/test_mp_regeneration_service.py`
- **test_a_failed_write_keeps_the_accrued_mp_for_the_next_tick()** (3 connections) — `server/tests/unit/game/magic/test_mp_regeneration_service.py`
- **test_a_regenerated_mp_tells_the_client()** (3 connections) — `server/tests/unit/game/magic/test_mp_regeneration_service.py`
- **test_a_write_removes_the_old_stored_fraction()** (3 connections) — `server/tests/unit/game/magic/test_mp_regeneration_service.py`
- **test_get_regen_multiplier()** (3 connections) — `server/tests/unit/game/magic/test_mp_regeneration_service.py`
- **test_item_computes_max_from_power()** (3 connections) — `server/tests/unit/game/magic/test_mp_regeneration_service.py`
- **test_item_for_an_unknown_player_fails()** (3 connections) — `server/tests/unit/game/magic/test_mp_regeneration_service.py`
- **test_rest_and_meditation_at_max_say_so()** (3 connections) — `server/tests/unit/game/magic/test_mp_regeneration_service.py`
- **test_rest_and_meditation_for_an_unknown_player_fail()** (3 connections) — `server/tests/unit/game/magic/test_mp_regeneration_service.py`
- **test_rest_without_a_registry_fails()** (3 connections) — `server/tests/unit/game/magic/test_mp_regeneration_service.py`
- **test_tick_at_max_writes_nothing()** (3 connections) — `server/tests/unit/game/magic/test_mp_regeneration_service.py`
- **test_tick_for_an_unknown_player_is_a_no_op()** (3 connections) — `server/tests/unit/game/magic/test_mp_regeneration_service.py`
- *... and 8 more nodes in this community*

## Relationships

- [PlayerSnapshot](PlayerSnapshot.md) (3 shared connections)
- [LucidityHarness](LucidityHarness.md) (3 shared connections)
- [lifespan_magic.py](lifespan_magic.py.md) (3 shared connections)
- [LoggedHTTPException](LoggedHTTPException.md) (3 shared connections)
- [lucidity_registry](lucidity_registry.md) (2 shared connections)
- [player_service.py](player_service.py.md) (2 shared connections)
- [player_snapshot.py](player_snapshot.py.md) (1 shared connections)
- [PlayerAggregate](PlayerAggregate.md) (1 shared connections)

## Source Files

- `server/tests/unit/game/magic/test_mp_regeneration_service.py`

## Audit Trail

- EXTRACTED: 91 (95%)
- INFERRED: 5 (5%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*