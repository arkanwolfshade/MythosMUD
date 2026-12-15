# AsyncPersistenceLayer

> God node · 256 connections · `server/async_persistence.py`

**Community:** [AsyncPersistenceLayer](AsyncPersistenceLayer.md)

## Connections by Relation

### calls
- _integration() `EXTRACTED`
- test_a_failure_late_in_the_transaction_rolls_back_both_the_player_and_the_box() `EXTRACTED`
- test_deposit_and_withdraw_commit_the_player_and_the_box_together() `EXTRACTED`
- test_a_failure_late_in_the_death_rolls_back_the_corpse_and_keeps_the_player_dressed() `EXTRACTED`
- test_death_moves_carried_and_worn_gear_onto_a_corpse_in_one_transaction() `EXTRACTED`
- .initialize() `EXTRACTED`
- _layer() `EXTRACTED`
- async_persistence_layer() `EXTRACTED`
- test_async_persistence_layer_init_deprecated_params() `EXTRACTED`
- test_async_persistence_layer_init_skip_room_cache() `EXTRACTED`
- test_async_persistence_layer_init_with_room_cache() `EXTRACTED`

### contains
- async_persistence.py `EXTRACTED`

### imports
- [server/dependencies.py](server-dependencies.py.md) `EXTRACTED`
- maps.py `EXTRACTED`
- [rooms.py](rooms.py.md) `EXTRACTED`
- api/character_creation.py `EXTRACTED`
- api/monitoring.py `EXTRACTED`
- test_async_persistence_delegates.py `EXTRACTED`
- [container_endpoints_basic.py](container_endpoints_basic.py.md) `EXTRACTED`
- [player_service.py](player_service.py.md) `EXTRACTED`
- [combat_turn_participant_actions.py](combat_turn_participant_actions.py.md) `EXTRACTED`
- lifecycle_manager.py `EXTRACTED`
- [endpoints.py](endpoints.py.md) `EXTRACTED`
- npc_base.py `EXTRACTED`
- [test_passive_lucidity_flux_service.py](test_passive_lucidity_flux_service.py.md) `EXTRACTED`
- movement_service.py `EXTRACTED`
- npc_combat_integration_service.py `EXTRACTED`
- population_control.py `EXTRACTED`
- [test_container_transfers.py](test_container_transfers.py.md) `EXTRACTED`
- bundles/game.py `EXTRACTED`
- combat_handler.py `EXTRACTED`
- rooms_helpers.py `EXTRACTED`

### inherits
- [AsyncPersistenceContainerFacade](AsyncPersistenceContainerFacade.md) `EXTRACTED`
- [AsyncPersistenceRoomFacade](AsyncPersistenceRoomFacade.md) `EXTRACTED`

### method
- ._fresh() `EXTRACTED`
- .adjust_corruption() `EXTRACTED`
- .__init__() `EXTRACTED`
- .add_player_effect() `EXTRACTED`
- .get_player_by_id() `EXTRACTED`
- .get_players_by_user_id() `EXTRACTED`
- .get_active_players_by_user_id() `EXTRACTED`
- .get_player_by_user_id() `EXTRACTED`
- .list_players() `EXTRACTED`
- .get_players_not_clearly_alive() `EXTRACTED`
- .get_players_batch() `EXTRACTED`
- .update_player_last_active() `EXTRACTED`
- .apply_lucidity_loss() `EXTRACTED`
- .apply_lucidity_gain() `EXTRACTED`
- ._adjust_lucidity() `EXTRACTED`
- .apply_fear() `EXTRACTED`
- .gain_occult_knowledge() `EXTRACTED`
- ._adjust_stat() `EXTRACTED`
- ._health() `EXTRACTED`
- .heal_player() `EXTRACTED`

### rationale_for
- Async persistence layer: async PostgreSQL operations (SQLAlchemy async… `EXTRACTED`

### references
- transfer_items() `EXTRACTED`
- create_character_with_stats() `EXTRACTED`
- open_container() `EXTRACTED`
- close_container() `EXTRACTED`
- tutorial_skip_eligibility() `EXTRACTED`
- emit_close_container_event() `EXTRACTED`
- .__init__() `EXTRACTED`
- validate_room_integrity() `EXTRACTED`
- apply_tutorial_skip() `EXTRACTED`
- .__init__() `EXTRACTED`
- validate_exit() `EXTRACTED`
- validate_player_room_membership() `EXTRACTED`
- refuse_ineligible_skip() `EXTRACTED`
- .__init__() `EXTRACTED`
- tutorial_skip_eligible() `EXTRACTED`
- .__init__() `EXTRACTED`
- ._init_npc_submodules() `EXTRACTED`
- .__init__() `EXTRACTED`
- ._get_persistence_from_app() `EXTRACTED`
- .__init__() `EXTRACTED`

### uses
- [CombatCommandHandler](CombatCommandHandler.md) `INFERRED`
- HolidayService `INFERRED`
- _make_service() `INFERRED`
- ScheduleService `INFERRED`
- [CombatDeathHandler](CombatDeathHandler.md) `INFERRED`
- get_container_async_persistence() `INFERRED`
- PlayerEffectOptions `INFERRED`
- test_a_stale_full_row_save_keeps_the_stored_dp_and_death_room() `INFERRED`
- test_the_status_effect_tick_racing_a_pickup_loses_neither() `INFERRED`
- subscribe_npc_dialogue_events() `INFERRED`
- test_a_stale_full_row_save_keeps_the_stored_corruption() `INFERRED`
- test_a_stale_full_row_save_keeps_the_stored_mp() `INFERRED`
- test_a_move_racing_a_posture_change_loses_neither() `INFERRED`
- [PlayerEffectsWriting](PlayerEffectsWriting.md) `INFERRED`
- _LifecycleManagerForDeath `INFERRED`
- test_box_is_created_once_and_stacks_persist_in_order_without_trimming() `INFERRED`
- test_deleting_the_owner_leaves_an_orphaned_box_nobody_can_look_up() `INFERRED`
- test_a_save_of_a_copy_loaded_before_an_award_keeps_the_xp_and_level() `INFERRED`
- test_a_tick_save_of_a_copy_loaded_before_a_pickup_keeps_the_amulet() `INFERRED`
- test_a_save_of_a_copy_loaded_before_the_change_keeps_it() `INFERRED`

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*