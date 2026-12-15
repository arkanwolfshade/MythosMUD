# test_combat_player_dp.py

> 28 nodes

## Key Concepts

- **test_combat_player_dp.py** (28 connections) — `server/tests/unit/services/test_combat_player_dp.py`
- **Fight** (19 connections) — `server/tests/unit/services/test_combat_player_dp.py`
- **asyncio** (12 connections)
- **RecordingBus** (5 connections) — `server/tests/unit/services/test_combat_player_dp.py`
- **.__init__()** (4 connections) — `server/tests/unit/services/test_combat_player_dp.py`
- **test_a_heal_during_combat_survives_the_next_hit()** (4 connections) — `server/tests/unit/services/test_combat_player_dp.py`
- **test_a_hit_counts_from_damage_taken_outside_combat_and_never_raises_dp()** (4 connections) — `server/tests/unit/services/test_combat_player_dp.py`
- **test_a_round_acts_on_the_refreshed_dp()** (4 connections) — `server/tests/unit/services/test_combat_player_dp.py`
- **_ordinary_room()** (3 connections) — `server/tests/unit/services/test_combat_player_dp.py`
- **test_a_failed_commit_lands_no_damage_and_tells_nobody()** (3 connections) — `server/tests/unit/services/test_combat_player_dp.py`
- **test_a_hit_on_a_player_with_no_row_still_lands_on_the_participant()** (3 connections) — `server/tests/unit/services/test_combat_player_dp.py`
- **test_a_hit_that_changes_nothing_writes_nothing()** (3 connections) — `server/tests/unit/services/test_combat_player_dp.py`
- **test_a_hit_that_crosses_the_death_line_from_live_dp_reports_the_death()** (3 connections) — `server/tests/unit/services/test_combat_player_dp.py`
- **test_a_refresh_keeps_the_last_known_dp_for_a_player_with_no_row()** (3 connections) — `server/tests/unit/services/test_combat_player_dp.py`
- **test_a_refresh_leaves_npcs_alone()** (3 connections) — `server/tests/unit/services/test_combat_player_dp.py`
- **test_a_refresh_lets_a_healed_player_act_again()** (3 connections) — `server/tests/unit/services/test_combat_player_dp.py`
- **test_an_npc_target_never_touches_the_registry()** (3 connections) — `server/tests/unit/services/test_combat_player_dp.py`
- **test_the_dp_is_committed_with_its_posture_before_the_client_hears_of_it()** (3 connections) — `server/tests/unit/services/test_combat_player_dp.py`
- **.publish()** (2 connections) — `server/tests/unit/services/test_combat_player_dp.py`
- **MonkeyPatch** (2 connections)
- **.dp_events()** (1 connections) — `server/tests/unit/services/test_combat_player_dp.py`
- **.live_dp()** (1 connections) — `server/tests/unit/services/test_combat_player_dp.py`
- **.__init__()** (1 connections) — `server/tests/unit/services/test_combat_player_dp.py`
- **BaseEvent** (1 connections)
- **fixture** (1 connections)
- *... and 3 more nodes in this community*

## Relationships

- [player_snapshot.py](player_snapshot.py.md) (6 shared connections)
- [CombatService](CombatService.md) (3 shared connections)
- [LucidityHarness](LucidityHarness.md) (2 shared connections)
- [lucidity_registry](lucidity_registry.md) (2 shared connections)
- [event_types.py](event_types.py.md) (2 shared connections)
- [models/combat.py](models-combat.py.md) (1 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (1 shared connections)
- [PlayerAggregate](PlayerAggregate.md) (1 shared connections)

## Source Files

- `server/tests/unit/services/test_combat_player_dp.py`

## Audit Trail

- EXTRACTED: 66 (94%)
- INFERRED: 4 (6%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*