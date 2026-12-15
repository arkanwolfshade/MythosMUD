# test_game_tick_lucidity_drain.py

> 29 nodes

## Key Concepts

- **test_game_tick_lucidity_drain.py** (36 connections) — `server/tests/unit/app/test_game_tick_lucidity_drain.py`
- **Rig** (17 connections) — `server/tests/unit/app/test_game_tick_lucidity_drain.py`
- **_effect()** (17 connections) — `server/tests/unit/app/test_game_tick_lucidity_drain.py`
- **_make_rig()** (16 connections) — `server/tests/unit/app/test_game_tick_lucidity_drain.py`
- **asyncio** (16 connections)
- **MonkeyPatch** (11 connections)
- **test_the_tick_routes_a_drain_effect_to_the_drain()** (9 connections) — `server/tests/unit/app/test_game_tick_lucidity_drain.py`
- **test_liabilities_are_suppressed_only_when_the_effect_says_so()** (6 connections) — `server/tests/unit/app/test_game_tick_lucidity_drain.py`
- **test_the_beat_uses_the_tier_of_the_players_lcd_right_now()** (6 connections) — `server/tests/unit/app/test_game_tick_lucidity_drain.py`
- **test_a_beat_after_the_drain_ends_never_fires()** (5 connections) — `server/tests/unit/app/test_game_tick_lucidity_drain.py`
- **test_a_player_already_at_the_floor_just_loses_the_effect()** (5 connections) — `server/tests/unit/app/test_game_tick_lucidity_drain.py`
- **test_each_hallucination_beat_fires_once_on_its_second()** (5 connections) — `server/tests/unit/app/test_game_tick_lucidity_drain.py`
- **test_no_beat_fires_once_the_player_is_at_the_floor()** (5 connections) — `server/tests/unit/app/test_game_tick_lucidity_drain.py`
- **test_the_floor_is_configurable()** (5 connections) — `server/tests/unit/app/test_game_tick_lucidity_drain.py`
- **test_the_last_step_lands_exactly_on_the_floor_and_removes_the_effect()** (5 connections) — `server/tests/unit/app/test_game_tick_lucidity_drain.py`
- **test_the_lcd_loss_is_made_in_the_callers_unit_and_announced_only_after_it()** (5 connections) — `server/tests/unit/app/test_game_tick_lucidity_drain.py`
- **test_the_rate_accelerates_on_schedule()** (5 connections) — `server/tests/unit/app/test_game_tick_lucidity_drain.py`
- **test_a_drain_with_an_unknown_kind_is_dropped_like_any_malformed_effect()** (4 connections) — `server/tests/unit/app/test_game_tick_lucidity_drain.py`
- **test_a_failing_hallucination_is_skipped_and_the_drain_still_advances()** (4 connections) — `server/tests/unit/app/test_game_tick_lucidity_drain.py`
- **test_a_malformed_effect_is_dropped_rather_than_retried_forever()** (4 connections) — `server/tests/unit/app/test_game_tick_lucidity_drain.py`
- **test_each_second_drains_the_rate_and_counts_the_second()** (4 connections) — `server/tests/unit/app/test_game_tick_lucidity_drain.py`
- **test_narration_is_sent_once_on_its_second()** (4 connections) — `server/tests/unit/app/test_game_tick_lucidity_drain.py`
- **parametrize** (2 connections)
- **.deltas()** (1 connections) — `server/tests/unit/app/test_game_tick_lucidity_drain.py`
- **.lcd()** (1 connections) — `server/tests/unit/app/test_game_tick_lucidity_drain.py`
- *... and 4 more nodes in this community*

## Relationships

- [LucidityService](LucidityService.md) (9 shared connections)
- [game_tick_status_effects.py](game_tick_status_effects.py.md) (8 shared connections)
- [PlayerAggregate](PlayerAggregate.md) (4 shared connections)
- [lucidity_registry](lucidity_registry.md) (3 shared connections)
- [LucidityHarness](LucidityHarness.md) (2 shared connections)
- [FakeDatabase](FakeDatabase.md) (1 shared connections)
- [CatatoniaObserverProtocol](CatatoniaObserverProtocol.md) (1 shared connections)
- [object](object.md) (1 shared connections)
- [game_tick_lucidity_drain.py](game_tick_lucidity_drain.py.md) (1 shared connections)

## Source Files

- `server/tests/unit/app/test_game_tick_lucidity_drain.py`

## Audit Trail

- EXTRACTED: 109 (94%)
- INFERRED: 7 (6%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*