# User

> God node · 232 connections · `server/models/user.py`

**Community:** [User](User.md)

## Connections by Relation

### calls
- _admin_user() `EXTRACTED`
- _create_player() `EXTRACTED`
- _user() `EXTRACTED`
- test_user_get_display_name_all_empty() `EXTRACTED`
- test_user_get_display_name_falls_back_to_id() `EXTRACTED`
- test_user_get_display_name_with_display_name() `EXTRACTED`
- test_user_get_display_name_with_empty_display_name() `EXTRACTED`
- test_user_get_display_name_without_display_name() `EXTRACTED`
- test_user_is_authenticated_when_active() `EXTRACTED`
- test_user_is_authenticated_when_inactive() `EXTRACTED`
- test_user_repr() `EXTRACTED`
- .create_user() `INFERRED`
- .verify_token() `INFERRED`
- .verify_token() `INFERRED`

### contains
- [models/user.py](models-user.py.md) `EXTRACTED`

### imports
- [server/models/__init__.py](server-models-__init__.py.md) `EXTRACTED`
- maps.py `EXTRACTED`
- [rooms.py](rooms.py.md) `EXTRACTED`
- test_admin_auth_service.py `EXTRACTED`
- test_maps.py `EXTRACTED`
- test_users.py `EXTRACTED`
- users.py `EXTRACTED`
- rooms_helpers.py `EXTRACTED`
- [test_metrics_endpoints.py](test_metrics_endpoints.py.md) `EXTRACTED`
- api/player_effects.py `EXTRACTED`
- [test_npc_definitions_api.py](test_npc_definitions_api.py.md) `EXTRACTED`
- [test_room_system_message_categories.py](test_room_system_message_categories.py.md) `EXTRACTED`
- api/game.py `EXTRACTED`
- npc_definitions_api.py `EXTRACTED`
- subject_controller.py `EXTRACTED`
- api/metrics.py `EXTRACTED`
- test_endpoints_register.py `EXTRACTED`
- [dialogue_definitions_api.py](dialogue_definitions_api.py.md) `EXTRACTED`
- test_container_exception_handlers.py `EXTRACTED`
- rooms_helpers_exits.py `EXTRACTED`

### inherits
- Base `EXTRACTED`
- SQLAlchemyBaseUserTableUUID `EXTRACTED`

### method
- .is_authenticated() `EXTRACTED`
- .get_display_name() `EXTRACTED`
- .__repr__() `EXTRACTED`

### rationale_for
- User model for FastAPI Users v14+ with SQLAlchemy 2.0 typing. Extends… `EXTRACTED`

### references
- validate_admin_permission() `EXTRACTED`
- handle_transfer_items_exceptions() `EXTRACTED`
- get_item_catalog() `EXTRACTED`
- handle_open_container_exceptions() `EXTRACTED`
- handle_close_container_exceptions() `EXTRACTED`
- update_room_exit() `EXTRACTED`
- handle_loot_all_exceptions() `EXTRACTED`
- _prepare_ascii_map_context() `EXTRACTED`
- delete_room_exit() `EXTRACTED`
- _update_npc_definition_internal() `EXTRACTED`
- broadcast_message() `EXTRACTED`
- get_ascii_map() `EXTRACTED`
- get_ascii_minimap() `EXTRACTED`
- handle_create_room_exit() `EXTRACTED`
- handle_update_room() `EXTRACTED`
- get_npc_definitions() `EXTRACTED`
- create_npc_spawn_rule() `EXTRACTED`
- get_npc_spawn_rules() `EXTRACTED`
- create_room_exit() `EXTRACTED`
- update_room() `EXTRACTED`

### uses
- Base `INFERRED`
- [Invite](Invite.md) `INFERRED`
- _admin_user() `INFERRED`
- test_login_user_authenticate_raises_exception() `INFERRED`
- test_register_user_duplicate_username() `INFERRED`
- test_admin_broadcast_event_is_system_info() `INFERRED`
- test_db_connectivity_create_and_read_user() `INFERRED`
- test_cleanup_deletes_rows_from_mutable_tables() `INFERRED`
- test_apply_exploration_filter_if_needed_calls_for_normal_user() `INFERRED`
- test_apply_exploration_filter_if_needed_skips_for_superuser() `INFERRED`
- test_login_user_authenticate_returns_none() `INFERRED`
- test_login_user_generic_exception() `INFERRED`
- test_login_user_id_mismatch() `INFERRED`
- test_login_user_invalid_credentials() `INFERRED`
- test_login_user_no_email() `INFERRED`
- test_get_ascii_minimap_success() `INFERRED`
- test_get_current_superuser_failure() `INFERRED`
- test_get_current_superuser_with_none_user() `INFERRED`
- test_get_current_verified_user_failure() `INFERRED`
- test_get_current_verified_user_with_none_user() `INFERRED`

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*