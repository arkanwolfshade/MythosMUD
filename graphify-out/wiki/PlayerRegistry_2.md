# PlayerRegistry

> God node · 309 connections · `server/game/player_registry/registry.py`

**Community:** [PlayerRegistry](PlayerRegistry.md)

## Connections by Relation

### calls
- lucidity_registry() `EXTRACTED`
- _registry() `EXTRACTED`
- _world() `EXTRACTED`
- install_player_registry() `EXTRACTED`
- _harness() `EXTRACTED`
- test_a_failure_late_in_the_transaction_rolls_back_both_the_player_and_the_box() `EXTRACTED`
- test_deposit_and_withdraw_commit_the_player_and_the_box_together() `EXTRACTED`
- test_a_failure_late_in_the_death_rolls_back_the_corpse_and_keeps_the_player_dressed() `EXTRACTED`
- _granter() `EXTRACTED`
- _registry() `EXTRACTED`
- _finisher() `EXTRACTED`
- test_tutorial_reentry_gives_stranded_player_a_fresh_instance() `EXTRACTED`
- test_death_moves_carried_and_worn_gear_onto_a_corpse_in_one_transaction() `EXTRACTED`
- test_a_move_racing_a_posture_change_loses_neither() `EXTRACTED`
- test_lost_instance_is_replaced_populated_and_its_leftovers_are_cleared() `EXTRACTED`
- _registry() `EXTRACTED`
- ._init_player_registry() `EXTRACTED`
- test_box_is_created_once_and_stacks_persist_in_order_without_trimming() `EXTRACTED`
- test_deleting_the_owner_leaves_an_orphaned_box_nobody_can_look_up() `EXTRACTED`
- test_a_save_of_a_copy_loaded_before_an_award_keeps_the_xp_and_level() `EXTRACTED`

### contains
- registry.py `EXTRACTED`

### imports
- player_registry.py `EXTRACTED`
- [server/dependencies.py](server-dependencies.py.md) `EXTRACTED`
- server/game/player_registry/__init__.py `EXTRACTED`
- [test_container_bundles.py](test_container_bundles.py.md) `EXTRACTED`
- [test_player_presence_tracker.py](test_player_presence_tracker.py.md) `EXTRACTED`
- test_quest_service.py `EXTRACTED`
- combat_service.py `EXTRACTED`
- [inventory_command_helpers.py](inventory_command_helpers.py.md) `EXTRACTED`
- test_dependencies.py `EXTRACTED`
- [test_corpse_lifecycle_service.py](test_corpse_lifecycle_service.py.md) `EXTRACTED`
- player_presence_tracker.py `EXTRACTED`
- test_registry.py `EXTRACTED`
- lucidity_service.py `EXTRACTED`
- player_respawn_service.py `EXTRACTED`
- [container_endpoints_basic.py](container_endpoints_basic.py.md) `EXTRACTED`
- [player_service.py](player_service.py.md) `EXTRACTED`
- [game_tick_status_effects.py](game_tick_status_effects.py.md) `EXTRACTED`
- [test_first_exposure.py](test_first_exposure.py.md) `EXTRACTED`
- [command_handler_unified.py](command_handler_unified.py.md) `EXTRACTED`
- spell_effects.py `EXTRACTED`

### method
- .get() `EXTRACTED`
- ._lock_and_load() `EXTRACTED`
- ._open_unit() `EXTRACTED`
- .mutate_many() `EXTRACTED`
- ._load_if_needed() `EXTRACTED`
- ._flush_one() `EXTRACTED`
- ._lock() `EXTRACTED`
- .deleting() `EXTRACTED`
- .__init__() `EXTRACTED`
- .find_id_by_name() `EXTRACTED`
- .mutate() `EXTRACTED`
- .write_container() `EXTRACTED`
- ._evict_now() `EXTRACTED`
- ._commit_if_needed() `EXTRACTED`
- ._write() `EXTRACTED`
- ._write_pending() `EXTRACTED`
- ._row_is_gone() `EXTRACTED`
- .get_by_name() `EXTRACTED`
- .write_new() `EXTRACTED`
- .flush_dirty() `EXTRACTED`

### rationale_for
- Owns one PlayerAggregate per player that is touched (ADR-029 §3.1). `EXTRACTED`

### references
- player_registry() `EXTRACTED`
- transfer_items() `EXTRACTED`
- _make_service() `EXTRACTED`
- loot_all_items() `EXTRACTED`
- forward_to_bank_box() `EXTRACTED`
- get_player_registry() `EXTRACTED`
- _exit_setup() `EXTRACTED`
- skip_first_exposure() `EXTRACTED`
- restart_instance_run() `EXTRACTED`
- strip_instance_bound_items() `EXTRACTED`
- .transfer_to_container() `EXTRACTED`
- perform_debrief() `EXTRACTED`
- .__init__() `EXTRACTED`
- handle_hallucination_triggers() `EXTRACTED`
- _run_effect_second() `EXTRACTED`
- execute_transfer() `EXTRACTED`
- drain_second() `EXTRACTED`
- _process_player_status_effects() `EXTRACTED`
- make_stat_adjuster() `EXTRACTED`
- clear_instance_scoped_effects() `EXTRACTED`

### uses
- [PlayerAggregate](PlayerAggregate.md) `INFERRED`
- [RegistryPlayerReader](RegistryPlayerReader.md) `INFERRED`
- PlayerView `INFERRED`

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*