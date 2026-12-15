# DatabaseError

> God node · 300 connections · `server/exceptions.py`

**Community:** [DatabaseError](DatabaseError.md)

## Connections by Relation

### calls
- ._execute_create_npc_definition() `EXTRACTED`
- ._execute_npc_update() `EXTRACTED`
- ._execute_create_spawn_rule() `EXTRACTED`
- ._get_room_uuid_by_stable_id() `EXTRACTED`
- .mark_room_as_explored() `EXTRACTED`
- .get_npc_definitions() `EXTRACTED`
- .is_room_explored() `EXTRACTED`
- .get_spawn_rules() `EXTRACTED`
- .get_explored_rooms() `EXTRACTED`
- .get_system_statistics() `EXTRACTED`
- .delete() `EXTRACTED`
- test_determine_error_type_from_exception_uses_attr() `EXTRACTED`
- test_canonical_room_id_impl_database_error() `EXTRACTED`
- .create_container() `EXTRACTED`
- test_mark_room_as_explored_sync_with_error_handler() `EXTRACTED`
- test_is_transient_error_cause_chain_connection_closed() `INFERRED`
- test_is_transient_error_wrapped_connection_closed() `INFERRED`
- .get_player_ids_with_effects() `EXTRACTED`
- .load_active() `EXTRACTED`
- test_seed_new_container_items_skips_bad_rows_and_handles_ensure_error() `EXTRACTED`

### contains
- server/exceptions.py `EXTRACTED`

### imports
- [test_player_presence_tracker.py](test_player_presence_tracker.py.md) `EXTRACTED`
- database.py `EXTRACTED`
- [connection_manager_methods.py](connection_manager_methods.py.md) `EXTRACTED`
- maps.py `EXTRACTED`
- player_presence_tracker.py `EXTRACTED`
- [test_player_death_service.py](test_player_death_service.py.md) `EXTRACTED`
- player_respawn_service.py `EXTRACTED`
- [test_container_persistence_async_helpers.py](test_container_persistence_async_helpers.py.md) `EXTRACTED`
- api/players.py `EXTRACTED`
- [test_user_manager.py](test_user_manager.py.md) `EXTRACTED`
- [test_container_persistence_extended_row_helpers.py](test_container_persistence_extended_row_helpers.py.md) `EXTRACTED`
- [player_service.py](player_service.py.md) `EXTRACTED`
- container_persistence.py `EXTRACTED`
- test_maps.py `EXTRACTED`
- test_admin_commands.py `EXTRACTED`
- [test_talk_command.py](test_talk_command.py.md) `EXTRACTED`
- [test_connection_delegates.py](test_connection_delegates.py.md) `EXTRACTED`
- [game_tick_status_effects.py](game_tick_status_effects.py.md) `EXTRACTED`
- [test_connection_session_management.py](test_connection_session_management.py.md) `EXTRACTED`
- [test_npc_service.py](test_npc_service.py.md) `EXTRACTED`

### inherits
- MythosMUDError `EXTRACTED`

### method
- .__init__() `EXTRACTED`

### rationale_for
- Database operation errors. `EXTRACTED`

### uses
- [CombatTurnProcessor](CombatTurnProcessor.md) `INFERRED`
- GameBundle `INFERRED`
- PlayerDeathService `INFERRED`
- [PlayerRepository](PlayerRepository.md) `INFERRED`
- [ConnectionCleaner](ConnectionCleaner.md) `INFERRED`
- DialogueDefinitionRepository `INFERRED`
- MPRegenerationService `INFERRED`
- SkillRepository `INFERRED`
- MythosTimeEventConsumer `INFERRED`
- [RoomCacheLoader](RoomCacheLoader.md) `INFERRED`
- PlayerSkillRepository `INFERRED`
- [_FakeMuteRepository](_FakeMuteRepository.md) `INFERRED`
- FakeBankPersistence `INFERRED`
- QuestRewardsMixin `INFERRED`
- PlayerMuteRepository `INFERRED`
- FakeBankPersistence `INFERRED`
- PlayerSpellRepository `INFERRED`
- PlayerEffectRepository `INFERRED`
- fetch_players_not_clearly_alive() `INFERRED`
- _apply_mp_modify() `INFERRED`

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*