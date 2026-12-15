# LoggedHTTPException

> God node · 376 connections · `server/exceptions.py`

**Community:** [LoggedHTTPException](LoggedHTTPException.md)

## Connections by Relation

### calls
- create_character_with_stats() `EXTRACTED`
- get_item_catalog() `EXTRACTED`
- handle_container_service_error() `EXTRACTED`
- get_player_id_from_user() `EXTRACTED`
- update_room_exit() `EXTRACTED`
- get_player_quests() `EXTRACTED`
- delete_room_exit() `EXTRACTED`
- _update_npc_definition_internal() `EXTRACTED`
- _start_login_grace_period_body() `EXTRACTED`
- handle_create_room_exit() `EXTRACTED`
- handle_update_room() `EXTRACTED`
- get_npc_definitions() `EXTRACTED`
- spawn_npc_instance() `EXTRACTED`
- create_npc_spawn_rule() `EXTRACTED`
- get_npc_spawn_rules() `EXTRACTED`
- validate_character_stats() `EXTRACTED`
- get_player() `EXTRACTED`
- select_character() `EXTRACTED`
- get_system_metrics() `EXTRACTED`
- create_dialogue_definition() `EXTRACTED`

### contains
- server/exceptions.py `EXTRACTED`

### imports
- maps.py `EXTRACTED`
- [rooms.py](rooms.py.md) `EXTRACTED`
- api/character_creation.py `EXTRACTED`
- api/monitoring.py `EXTRACTED`
- test_players_api_coverage.py `EXTRACTED`
- api/players.py `EXTRACTED`
- [test_monitoring_endpoints.py](test_monitoring_endpoints.py.md) `EXTRACTED`
- test_maps.py `EXTRACTED`
- [endpoints.py](endpoints.py.md) `EXTRACTED`
- test_exceptions.py `EXTRACTED`
- test_container_helpers.py `EXTRACTED`
- [test_real_time_helpers.py](test_real_time_helpers.py.md) `EXTRACTED`
- rooms_helpers.py `EXTRACTED`
- [test_item_catalog.py](test_item_catalog.py.md) `EXTRACTED`
- api/container_helpers.py `EXTRACTED`
- [real_time.py](real_time.py.md) `EXTRACTED`
- [test_metrics_endpoints.py](test_metrics_endpoints.py.md) `EXTRACTED`
- api/player_effects.py `EXTRACTED`
- [test_npc_definitions_api.py](test_npc_definitions_api.py.md) `EXTRACTED`
- test_rooms_write_api.py `EXTRACTED`

### inherits
- LoggedException `EXTRACTED`
- HTTPException `EXTRACTED`

### method
- .__init__() `EXTRACTED`

### rationale_for
- HTTPException with automatic logging. This class extends FastAPI's… `EXTRACTED`

### references
- ._handle_logged_http_exception() `EXTRACTED`
- ._get_logged_http_user_friendly_message() `EXTRACTED`

### uses
- [TestMonitoringEndpoints](TestMonitoringEndpoints.md) `INFERRED`
- TestRollCharacterStats `INFERRED`
- test_a_failed_loot_maps_to_its_status() `INFERRED`
- TestHandleTransferItemsExceptions `INFERRED`
- TestHandleOpenContainerExceptions `INFERRED`
- TestHelperFunctions `INFERRED`
- TestOpenContainer `INFERRED`
- TestTransferItems `INFERRED`
- test_create_room_exit_duplicate_direction_409() `INFERRED`
- test_an_unauthenticated_loot_is_refused() `INFERRED`
- TestHandleLootAllExceptions `INFERRED`
- test_apply_lucidity_loss_validation_maps_to_404() `INFERRED`
- test_create_room_exit_source_room_missing_404() `INFERRED`
- test_create_room_exit_target_room_missing_404() `INFERRED`
- test_update_room_exit_not_found_404() `INFERRED`
- TestCreateCharacterWithStats `INFERRED`
- TestHandleContainerServiceErrorEdgeCases `INFERRED`
- test_delete_room_exit_not_found_404() `INFERRED`
- test_update_room_invalid_environment_422() `INFERRED`
- test_update_room_room_missing_404() `INFERRED`

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*