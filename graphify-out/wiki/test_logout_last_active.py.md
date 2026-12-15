# test_logout_last_active.py

> 21 nodes

## Key Concepts

- **test_logout_last_active.py** (18 connections) — `server/tests/unit/commands/test_logout_last_active.py`
- **_harness()** (9 connections) — `server/tests/unit/commands/test_command_handler_character_lookup.py`
- **_Persistence** (7 connections) — `server/tests/unit/commands/test_logout_last_active.py`
- **_ConnectionManager** (6 connections) — `server/tests/unit/commands/test_logout_last_active.py`
- **test_logout_stamps_last_active_and_leaves_the_registry_posture_alone()** (5 connections) — `server/tests/unit/commands/test_logout_last_active.py`
- **test_quit_stamps_last_active_without_saving_the_row()** (5 connections) — `server/tests/unit/commands/test_logout_last_active.py`
- **_written_changes()** (5 connections) — `server/tests/unit/commands/test_logout_last_active.py`
- **test_logout_without_a_registry_still_logs_the_player_out()** (4 connections) — `server/tests/unit/commands/test_logout_last_active.py`
- **SimpleNamespace** (4 connections)
- **UUID** (4 connections)
- **.__init__()** (3 connections) — `server/tests/unit/commands/test_logout_last_active.py`
- **asyncio** (3 connections)
- **.force_disconnect_player()** (2 connections) — `server/tests/unit/commands/test_logout_last_active.py`
- **.__init__()** (2 connections) — `server/tests/unit/commands/test_logout_last_active.py`
- **.get_player_by_name()** (2 connections) — `server/tests/unit/commands/test_logout_last_active.py`
- **.save_player()** (2 connections) — `server/tests/unit/commands/test_logout_last_active.py`
- **.get_online_player_by_display_name()** (1 connections) — `server/tests/unit/commands/test_logout_last_active.py`
- **Logout and quit stamp ``last_active`` through the player registry and write…** (1 connections) — `server/tests/unit/commands/test_logout_last_active.py`
- **One player for any name; saving the whole row is not expected any more.** (1 connections) — `server/tests/unit/commands/test_logout_last_active.py`
- **Remembers who was marked as an intentional disconnect; its cached position says…** (1 connections) — `server/tests/unit/commands/test_logout_last_active.py`
- **What the registry's sweep would write for the player: the players-row columns…** (1 connections) — `server/tests/unit/commands/test_logout_last_active.py`

## Relationships

- [FakeDatabase](FakeDatabase.md) (8 shared connections)
- [logout_commands.py](logout_commands.py.md) (7 shared connections)
- [command_handler_unified.py](command_handler_unified.py.md) (4 shared connections)
- [lucidity_registry](lucidity_registry.md) (1 shared connections)
- [LucidityHarness](LucidityHarness.md) (1 shared connections)
- [PlayerRegistry](PlayerRegistry.md) (1 shared connections)
- [PlayerAggregate](PlayerAggregate.md) (1 shared connections)
- [PlayerRowPart](PlayerRowPart.md) (1 shared connections)

## Source Files

- `server/tests/unit/commands/test_command_handler_character_lookup.py`
- `server/tests/unit/commands/test_logout_last_active.py`

## Audit Trail

- EXTRACTED: 50 (91%)
- INFERRED: 5 (9%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*