# LucidityHarness

> 55 nodes

## Key Concepts

- **LucidityHarness** (97 connections) — `server/tests/fixtures/shared/player_registry.py`
- **test_player_respawn_debrief.py** (18 connections) — `server/tests/unit/services/test_player_respawn_debrief.py`
- **test_skills_command_registry.py** (12 connections) — `server/tests/unit/commands/test_skills_command_registry.py`
- **UUID** (11 connections)
- **test_exploration_commands.py** (10 connections) — `server/tests/unit/commands/test_exploration_commands.py`
- **handle_explore_command()** (9 connections) — `server/commands/exploration_commands.py`
- **_registry_knowing()** (7 connections) — `server/tests/unit/commands/test_exploration_commands.py`
- **_skills()** (7 connections) — `server/tests/unit/commands/test_skills_command_registry.py`
- **_character()** (6 connections) — `server/tests/unit/commands/test_skills_command_registry.py`
- **test_a_sanitarium_respawn_still_leaves_a_pending_debrief()** (6 connections) — `server/tests/unit/services/test_player_respawn_debrief.py`
- **_debrief_pending_until()** (5 connections) — `server/tests/unit/services/test_player_respawn_debrief.py`
- **_harness()** (5 connections) — `server/tests/unit/services/test_player_respawn_debrief.py`
- **test_a_delirium_respawn_leaves_a_pending_debrief_in_the_same_commit()** (5 connections) — `server/tests/unit/services/test_player_respawn_debrief.py`
- **test_a_sanitarium_respawn_wakes_the_player_in_the_recovery_ward()** (5 connections) — `server/tests/unit/services/test_player_respawn_debrief.py`
- **.cooldowns()** (4 connections) — `server/tests/fixtures/shared/player_registry.py`
- **.corruption_cooldowns()** (4 connections) — `server/tests/fixtures/shared/player_registry.py`
- **.effects()** (4 connections) — `server/tests/fixtures/shared/player_registry.py`
- **.lucidity()** (4 connections) — `server/tests/fixtures/shared/player_registry.py`
- **test_handle_explore_command_for_an_unknown_character_is_an_error()** (4 connections) — `server/tests/unit/commands/test_exploration_commands.py`
- **test_handle_explore_command_names_the_character_and_explores()** (4 connections) — `server/tests/unit/commands/test_exploration_commands.py`
- **test_the_target_defaults_to_the_calling_player()** (4 connections) — `server/tests/unit/commands/test_exploration_commands.py`
- **test_a_known_character_gets_their_skills()** (4 connections) — `server/tests/unit/commands/test_skills_command_registry.py`
- **test_an_unknown_character_is_reported_and_no_skills_are_read()** (4 connections) — `server/tests/unit/commands/test_skills_command_registry.py`
- **test_the_characters_own_account_id_is_used_when_the_session_has_none()** (4 connections) — `server/tests/unit/commands/test_skills_command_registry.py`
- **test_a_delirium_respawn_wakes_the_player_in_the_recovery_ward()** (4 connections) — `server/tests/unit/services/test_player_respawn_debrief.py`
- *... and 30 more nodes in this community*

## Relationships

- [lucidity_registry](lucidity_registry.md) (12 shared connections)
- [PlayerAggregate](PlayerAggregate.md) (11 shared connections)
- [PlayerRespawnService](PlayerRespawnService.md) (9 shared connections)
- [PlayerEffectsPart](PlayerEffectsPart.md) (5 shared connections)
- [player_snapshot.py](player_snapshot.py.md) (5 shared connections)
- [lifespan_magic.py](lifespan_magic.py.md) (4 shared connections)
- [test_level_service.py](test_level_service.py.md) (4 shared connections)
- [test_npc_combat_integration_registry.py](test_npc_combat_integration_registry.py.md) (4 shared connections)
- [test_active_lucidity_service.py](test_active_lucidity_service.py.md) (4 shared connections)
- [test_player_respawn_service.py](test_player_respawn_service.py.md) (4 shared connections)
- [test_cleanse_command.py](test_cleanse_command.py.md) (3 shared connections)
- [test_follow_commands_registry.py](test_follow_commands_registry.py.md) (3 shared connections)

## Source Files

- `server/commands/exploration_commands.py`
- `server/tests/fixtures/shared/player_registry.py`
- `server/tests/unit/commands/test_exploration_commands.py`
- `server/tests/unit/commands/test_skills_command_registry.py`
- `server/tests/unit/services/test_player_respawn_debrief.py`

## Audit Trail

- EXTRACTED: 144 (71%)
- INFERRED: 59 (29%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*