# PlayerSnapshot

> God node · 506 connections · `server/models/player_snapshot.py`

**Community:** [PlayerSnapshot](PlayerSnapshot.md)

## Connections by Relation

### calls
- row_to_player() `EXTRACTED`
- _player() `EXTRACTED`
- player_from_view() `EXTRACTED`
- _player() `EXTRACTED`
- Rig `EXTRACTED`
- ._build_new_player() `EXTRACTED`
- _handler() `EXTRACTED`
- test_apply_costs_without_a_registry_refuses() `EXTRACTED`
- _stored_player() `EXTRACTED`
- test_inside_a_unit_that_does_not_hold_the_player_the_database_read_answers() `EXTRACTED`
- .create_player() `EXTRACTED`
- test_action_context_accepts_a_player_snapshot() `EXTRACTED`
- test_a_quest_gate_with_an_unreadable_player_id_stays_open() `EXTRACTED`
- _player() `EXTRACTED`
- test_clearing_lost_instance_items_mirrors_the_commit_onto_the_connections_copy() `EXTRACTED`
- _gated_player() `EXTRACTED`
- test_fresh_swaps_in_the_registrys_copy_of_held_players_only_and_keeps_the_order() `EXTRACTED`
- _character() `EXTRACTED`
- test_clearing_lost_instance_items_without_a_registry_or_on_failure_keeps_the_player_and_never_raises() `EXTRACTED`
- test_a_name_looked_up_inside_a_unit_that_does_not_hold_the_player_falls_back_too() `EXTRACTED`

### contains
- [player_snapshot.py](player_snapshot.py.md) `EXTRACTED`

### imports
- async_persistence.py `EXTRACTED`
- connection_manager.py `EXTRACTED`
- [test_player_presence_tracker.py](test_player_presence_tracker.py.md) `EXTRACTED`
- [connection_manager_methods.py](connection_manager_methods.py.md) `EXTRACTED`
- [inventory_command_helpers.py](inventory_command_helpers.py.md) `EXTRACTED`
- [test_movement_service.py](test_movement_service.py.md) `EXTRACTED`
- player_presence_tracker.py `EXTRACTED`
- [test_player_death_service.py](test_player_death_service.py.md) `EXTRACTED`
- test_async_persistence_delegates.py `EXTRACTED`
- [test_talk_command.py](test_talk_command.py.md) `EXTRACTED`
- [test_websocket_initial_state.py](test_websocket_initial_state.py.md) `EXTRACTED`
- websocket_initial_state.py `EXTRACTED`
- [test_first_exposure.py](test_first_exposure.py.md) `EXTRACTED`
- [test_player_disconnect_handlers.py](test_player_disconnect_handlers.py.md) `EXTRACTED`
- game_tick_death.py `EXTRACTED`
- [test_npc_admin_commands.py](test_npc_admin_commands.py.md) `EXTRACTED`
- [look_command.py](look_command.py.md) `EXTRACTED`
- movement_service.py `EXTRACTED`
- [test_player_snapshot.py](test_player_snapshot.py.md) `EXTRACTED`
- [test_player_repository.py](test_player_repository.py.md) `EXTRACTED`

### method
- .get_stats() `EXTRACTED`
- ._apply() `EXTRACTED`
- .apply_stat_changes() `EXTRACTED`
- .apply_dp_decay() `EXTRACTED`
- .restore_to_full_health() `EXTRACTED`
- .apply_dp_change() `EXTRACTED`
- .is_mortally_wounded() `EXTRACTED`
- .is_dead() `EXTRACTED`
- .get_health_state() `EXTRACTED`
- .get_combat_stats() `EXTRACTED`
- .get_health_percentage() `EXTRACTED`
- .set_stats() `EXTRACTED`
- .set_inventory() `EXTRACTED`
- .is_alive() `EXTRACTED`
- .get_inventory() `EXTRACTED`
- .get_equipped_items() `EXTRACTED`
- .set_equipped_items() `EXTRACTED`
- .is_admin_user() `EXTRACTED`
- .set_admin_status() `EXTRACTED`
- .__repr__() `EXTRACTED`

### rationale_for
- A detached copy of a player: the row's columns, the carried and equipped items,… `EXTRACTED`

### references
- transfer_item_to_container() `EXTRACTED`
- change_inventory() `EXTRACTED`
- exit_refusal() `EXTRACTED`
- resolve_state_and_player() `EXTRACTED`
- track_player_connected_impl() `EXTRACTED`
- extract_player_name() `EXTRACTED`
- transfer_item_from_container() `EXTRACTED`
- handle_new_connection_setup() `EXTRACTED`
- _collect_disconnect_keys() `EXTRACTED`
- resolve_player() `EXTRACTED`
- find_wearable_container() `EXTRACTED`
- _put_transfer_finish() `EXTRACTED`
- _get_player_for_logout() `EXTRACTED`
- resolve_equip_item_index() `EXTRACTED`
- _handle_get_from_room() `EXTRACTED`
- _setup_look_command() `EXTRACTED`
- _process_mortally_wounded_player() `EXTRACTED`
- parse_container_items() `EXTRACTED`
- validate_put_command_inputs() `EXTRACTED`
- _put_resolve_container_id() `EXTRACTED`

### uses
- PlayerDeathService `INFERRED`
- [PlayerRepository](PlayerRepository.md) `INFERRED`
- DpChange `INFERRED`
- _assist() `INFERRED`
- _protect() `INFERRED`
- [SpellTargetingService](SpellTargetingService.md) `INFERRED`
- [PlayerRepositoryProtocol](PlayerRepositoryProtocol.md) `INFERRED`
- [PlayerSavePreparer](PlayerSavePreparer.md) `INFERRED`
- SpellCostsService `INFERRED`
- Rig `INFERRED`
- Rig `INFERRED`
- [FakePersistence](FakePersistence.md) `INFERRED`
- test_tutorial_reentry_gives_stranded_player_a_fresh_instance() `INFERRED`
- _bank_world() `INFERRED`
- test_lost_instance_is_replaced_populated_and_its_leftovers_are_cleared() `INFERRED`
- fetch_players_not_clearly_alive() `INFERRED`
- validate_and_fix_player_room() `INFERRED`
- load_assister() `INFERRED`
- test_save_player_still_writes_a_new_players_starting_inventory() `INFERRED`
- ActionRig `INFERRED`

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*