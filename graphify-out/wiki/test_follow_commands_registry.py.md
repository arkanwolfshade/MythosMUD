# test_follow_commands_registry.py

> 64 nodes

## Key Concepts

- **test_follow_commands_registry.py** (24 connections) — `server/tests/unit/commands/test_follow_commands_registry.py`
- **.async_persistence()** (20 connections) — `server/realtime/player_presence_tracker.py`
- **follow_commands.py** (19 connections) — `server/commands/follow_commands.py`
- **_FollowService** (16 connections) — `server/tests/unit/commands/test_follow_commands_registry.py`
- **handle_follow_command()** (15 connections) — `server/commands/follow_commands.py`
- **_alice()** (13 connections) — `server/tests/unit/commands/test_follow_commands_registry.py`
- **handle_following_command()** (12 connections) — `server/commands/follow_commands.py`
- **handle_unfollow_command()** (11 connections) — `server/commands/follow_commands.py`
- **test_follow_commands.py** (11 connections) — `server/tests/unit/commands/test_follow_commands.py`
- **_follow()** (10 connections) — `server/tests/unit/commands/test_follow_commands_registry.py`
- **_request()** (9 connections) — `server/tests/unit/commands/test_follow_commands_registry.py`
- **_get_container()** (8 connections) — `server/commands/follow_commands.py`
- **asyncio** (8 connections)
- **test_a_follower_the_registry_does_not_know_is_not_in_the_game()** (7 connections) — `server/tests/unit/commands/test_follow_commands_registry.py`
- **test_following_with_no_target_shows_the_usage_line()** (7 connections) — `server/tests/unit/commands/test_follow_commands_registry.py`
- **test_unfollow_by_a_character_the_registry_does_not_know_is_not_in_the_game()** (7 connections) — `server/tests/unit/commands/test_follow_commands_registry.py`
- **test_unfollow_passes_the_callers_id_and_returns_the_services_answer()** (7 connections) — `server/tests/unit/commands/test_follow_commands_registry.py`
- **_load_follow_context()** (6 connections) — `server/commands/follow_commands.py`
- **test_a_target_that_is_not_here_is_reported_and_no_request_is_made()** (6 connections) — `server/tests/unit/commands/test_follow_commands_registry.py`
- **test_following_a_player_asks_the_follow_service_with_the_callers_id_and_name()** (6 connections) — `server/tests/unit/commands/test_follow_commands_registry.py`
- **test_following_an_npc_is_asked_as_an_npc()** (6 connections) — `server/tests/unit/commands/test_follow_commands_registry.py`
- **test_following_shows_who_follows_whom_for_the_callers_id()** (6 connections) — `server/tests/unit/commands/test_follow_commands_registry.py`
- **test_handle_follow_no_persistence()** (6 connections) — `server/tests/unit/commands/test_follow_commands.py`
- **Any** (6 connections)
- **_Resolver** (5 connections) — `server/tests/unit/commands/test_follow_commands_registry.py`
- *... and 39 more nodes in this community*

## Relationships

- [test_alias_commands.py](test_alias_commands.py.md) (4 shared connections)
- [admin_setstat_command.py](admin_setstat_command.py.md) (4 shared connections)
- [TargetType](TargetType.md) (3 shared connections)
- [LucidityHarness](LucidityHarness.md) (3 shared connections)
- [logout_commands.py](logout_commands.py.md) (2 shared connections)
- [.container](container.md) (2 shared connections)
- [test_player_presence_tracker.py](test_player_presence_tracker.py.md) (2 shared connections)
- [CombatCommandHandler](CombatCommandHandler.md) (2 shared connections)
- [lucidity_registry](lucidity_registry.md) (2 shared connections)
- [TargetMatch](TargetMatch.md) (1 shared connections)
- [LoggedHTTPException](LoggedHTTPException.md) (1 shared connections)
- [lifespan_startup.py](lifespan_startup.py.md) (1 shared connections)

## Source Files

- `server/commands/follow_commands.py`
- `server/realtime/player_presence_tracker.py`
- `server/tests/unit/commands/test_follow_commands.py`
- `server/tests/unit/commands/test_follow_commands_registry.py`

## Audit Trail

- EXTRACTED: 160 (86%)
- INFERRED: 25 (14%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*