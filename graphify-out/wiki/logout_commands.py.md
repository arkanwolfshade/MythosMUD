# logout_commands.py

> 88 nodes

## Key Concepts

- **logout_commands.py** (33 connections) — `server/commands/logout_commands.py`
- **test_logout_commands.py** (33 connections) — `server/tests/unit/commands/test_logout_commands.py`
- **handle_logout_command()** (26 connections) — `server/commands/logout_commands.py`
- **.app()** (25 connections) — `server/commands/catalog_commands.py`
- **handle_quit_command()** (18 connections) — `server/commands/logout_commands.py`
- **.persistence()** (18 connections) — `server/game/magic/spell_effect_types.py`
- **asyncio** (17 connections)
- **_get_player_for_logout()** (15 connections) — `server/commands/logout_commands.py`
- **_clear_corrupted_cache_entry()** (12 connections) — `server/commands/logout_commands.py`
- **_disconnect_player_connections()** (9 connections) — `server/commands/logout_commands.py`
- **_is_player_in_combat_for_logout()** (9 connections) — `server/commands/logout_commands.py`
- **Any** (9 connections)
- **_player_registry_of()** (7 connections) — `server/commands/logout_commands.py`
- **_record_last_active()** (7 connections) — `server/commands/logout_commands.py`
- **_get_app_services()** (6 connections) — `server/commands/logout_commands.py`
- **test_logout_commands_helpers.py** (6 connections) — `server/tests/unit/commands/test_logout_commands_helpers.py`
- **_coerce_player_uuid()** (5 connections) — `server/commands/logout_commands.py`
- **_mark_quit_intentional()** (5 connections) — `server/commands/logout_commands.py`
- **_prepare_player_for_logout()** (5 connections) — `server/commands/logout_commands.py`
- **_resolve_disconnect_player_id()** (5 connections) — `server/commands/logout_commands.py`
- **_quit_harness()** (5 connections) — `server/tests/unit/commands/test_logout_commands.py`
- **test_handle_quit_command_acts_as_the_selected_character_not_the_account()** (5 connections) — `server/tests/unit/commands/test_logout_commands.py`
- **test_handle_quit_command_falls_back_to_the_account_username()** (5 connections) — `server/tests/unit/commands/test_logout_commands.py`
- **_force_disconnect_player()** (4 connections) — `server/commands/logout_commands.py`
- **test_disconnect_player_connections_error()** (4 connections) — `server/tests/unit/commands/test_logout_commands.py`
- *... and 63 more nodes in this community*

## Relationships

- [test_logout_last_active.py](test_logout_last_active.py.md) (7 shared connections)
- [TestLogoutCommand](TestLogoutCommand.md) (7 shared connections)
- [test_rest_command.py](test_rest_command.py.md) (5 shared connections)
- [PlayerSnapshot](PlayerSnapshot.md) (4 shared connections)
- [test_who_commands.py](test_who_commands.py.md) (4 shared connections)
- [fixture](fixture.md) (4 shared connections)
- [CombatCommandHandler](CombatCommandHandler.md) (3 shared connections)
- [test_lucidity_recovery_commands.py](test_lucidity_recovery_commands.py.md) (3 shared connections)
- [position_commands.py](position_commands.py.md) (3 shared connections)
- [rescue_commands.py](rescue_commands.py.md) (3 shared connections)
- [look_command.py](look_command.py.md) (3 shared connections)
- [PlayerRepositoryProtocol](PlayerRepositoryProtocol.md) (3 shared connections)

## Source Files

- `server/commands/catalog_commands.py`
- `server/commands/logout_commands.py`
- `server/game/magic/spell_effect_types.py`
- `server/tests/unit/commands/test_logout_commands.py`
- `server/tests/unit/commands/test_logout_commands_helpers.py`

## Audit Trail

- EXTRACTED: 201 (80%)
- INFERRED: 50 (20%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*