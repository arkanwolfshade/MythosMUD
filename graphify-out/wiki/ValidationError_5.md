# ValidationError

> God node · 336 connections · `server/exceptions.py`

**Community:** [ValidationError](ValidationError.md)

## Connections by Relation

### calls
- get_database_path() `EXTRACTED`
- ._move_in_unit() `EXTRACTED`
- handle_exception() `EXTRACTED`
- .test_roll_character_stats_profession_not_found() `EXTRACTED`
- test_get_database_path_none_url() `EXTRACTED`
- test_get_engine_raises_validation_error() `EXTRACTED`
- test_get_session_maker_raises_validation_error() `EXTRACTED`
- ._get_rooms_for_movement() `EXTRACTED`
- ._resolve_player_for_movement() `EXTRACTED`
- test_handle_delirium_validation_generic_500() `EXTRACTED`
- test_handle_delirium_validation_lucidity_keyword() `EXTRACTED`
- test_handle_delirium_validation_must_be_delirious() `EXTRACTED`
- test_handle_delirium_validation_not_found() `EXTRACTED`
- test_handle_respawn_validation_generic_500() `EXTRACTED`
- test_handle_respawn_validation_must_be_dead() `EXTRACTED`
- test_handle_respawn_validation_not_found() `EXTRACTED`
- test_handle_validation_error_security_sensitive() `EXTRACTED`
- test_parse_command_string_validation_error() `EXTRACTED`
- test_create_command_object_re_raises_mythos_validation_error() `EXTRACTED`
- test_process_command_string_mythos_validation_error() `EXTRACTED`

### contains
- server/exceptions.py `EXTRACTED`

### imports
- [command_service.py](command_service.py.md) `EXTRACTED`
- database.py `EXTRACTED`
- test_command_factories_inventory.py `EXTRACTED`
- [inventory_command_helpers.py](inventory_command_helpers.py.md) `EXTRACTED`
- [test_movement_service.py](test_movement_service.py.md) `EXTRACTED`
- api/character_creation.py `EXTRACTED`
- test_players_api_coverage.py `EXTRACTED`
- test_container_service.py `EXTRACTED`
- [test_container_persistence_async_helpers.py](test_container_persistence_async_helpers.py.md) `EXTRACTED`
- api/players.py `EXTRACTED`
- [test_container_persistence_extended_row_helpers.py](test_container_persistence_extended_row_helpers.py.md) `EXTRACTED`
- test_command_factories_utility.py `EXTRACTED`
- [player_service.py](player_service.py.md) `EXTRACTED`
- container_persistence.py `EXTRACTED`
- test_command_parser.py `EXTRACTED`
- test_command_factories_exploration.py `EXTRACTED`
- [command_parser.py](command_parser.py.md) `EXTRACTED`
- spell_effects.py `EXTRACTED`
- [test_database_helpers.py](test_database_helpers.py.md) `EXTRACTED`
- movement_service.py `EXTRACTED`

### inherits
- MythosMUDError `EXTRACTED`
- ActionRejectedError `EXTRACTED`

### method
- .__init__() `EXTRACTED`

### rationale_for
- Data validation errors (e.g. empty local/whisper message). Log at warning, not… `EXTRACTED`

### references
- _handle_delirium_respawn_validation_error() `EXTRACTED`
- _handle_respawn_validation_error() `EXTRACTED`
- _run_player_respawn() `EXTRACTED`
- _raise_roll_stats_validation_error() `EXTRACTED`
- ._handle_validation_error() `EXTRACTED`

### uses
- [DatabaseManager](DatabaseManager.md) `INFERRED`
- [SpellEffects](SpellEffects.md) `INFERRED`
- validate_room_data() `INFERRED`
- _initialize_npc_database() `INFERRED`
- TestRollCharacterStats `INFERRED`
- TestHandleTransferItemsExceptions `INFERRED`
- init_npc_db() `INFERRED`
- TestValidateRoomData `INFERRED`
- get_npc_database_path() `INFERRED`
- test_apply_lucidity_loss_validation_maps_to_404() `INFERRED`
- _create_engine_or_raise() `INFERRED`
- TestNPCDatabaseInitialization `INFERRED`
- fetch_user_by_username_case_insensitive() `INFERRED`
- load_database_url() `INFERRED`
- test_initialize_database_value_error() `INFERRED`
- validate_database_url() `INFERRED`
- _resolve_npc_database_url() `INFERRED`
- test_respawn_player_from_delirium_not_found() `INFERRED`
- test_respawn_player_not_found() `INFERRED`
- test_respawn_player_validation_error() `INFERRED`

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*