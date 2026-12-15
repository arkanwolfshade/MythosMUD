# CombatCommandHandler

> 104 nodes

## Key Concepts

- **CombatCommandHandler** (50 connections) — `server/commands/combat_handler.py`
- **get_combat_command_handler()** (27 connections) — `server/commands/combat_loader.py`
- **combat_loader.py** (27 connections) — `server/commands/combat_loader.py`
- **commands/combat.py** (23 connections) — `server/commands/combat.py`
- **test_combat_loader.py** (22 connections) — `server/tests/unit/commands/test_combat_loader.py`
- **_app_from_request()** (14 connections) — `server/commands/combat_loader.py`
- **CombatCommandHandlerExtras** (10 connections) — `server/commands/combat_handler.py`
- **.__init__()** (10 connections) — `server/commands/combat_handler.py`
- **handle_kick_command()** (9 connections) — `server/commands/combat_loader.py`
- **handle_punch_command()** (9 connections) — `server/commands/combat_loader.py`
- **handle_strike_command()** (9 connections) — `server/commands/combat_loader.py`
- **.check_and_interrupt_rest()** (8 connections) — `server/commands/combat_handler.py`
- **._get_persistence_from_app()** (8 connections) — `server/commands/combat_handler.py`
- **handle_assist_command()** (8 connections) — `server/commands/combat_loader.py`
- **handle_attack_command()** (8 connections) — `server/commands/combat_loader.py`
- **handle_flee_command()** (8 connections) — `server/commands/combat_loader.py`
- **handle_protect_command()** (8 connections) — `server/commands/combat_loader.py`
- **handle_taunt_command()** (8 connections) — `server/commands/combat_loader.py`
- **_mock_app_with_container()** (8 connections) — `server/tests/unit/commands/test_combat_loader.py`
- **AliasStorage** (8 connections)
- **Any** (6 connections)
- **asyncio** (6 connections)
- **.get_player_and_room()** (5 connections) — `server/commands/combat_handler.py`
- **.handle_assist_command()** (5 connections) — `server/commands/combat_handler.py`
- **AliasStorage** (5 connections)
- *... and 79 more nodes in this community*

## Relationships

- [command_parser.py](command_parser.py.md) (11 shared connections)
- [test_flee_command.py](test_flee_command.py.md) (9 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (7 shared connections)
- [test_combat_handler.py](test_combat_handler.py.md) (5 shared connections)
- [is_player_in_login_grace_period](is_player_in_login_grace_period.md) (5 shared connections)
- [CombatService](CombatService.md) (4 shared connections)
- [AsyncPersistenceLayer](AsyncPersistenceLayer.md) (4 shared connections)
- [test_alias_commands.py](test_alias_commands.py.md) (4 shared connections)
- [ConnectionManager](ConnectionManager.md) (3 shared connections)
- [logout_commands.py](logout_commands.py.md) (3 shared connections)
- [format_combat_status](format_combat_status.md) (3 shared connections)
- [test_player_schema_converter_weapon.py](test_player_schema_converter_weapon.py.md) (2 shared connections)

## Source Files

- `server/commands/combat.py`
- `server/commands/combat_handler.py`
- `server/commands/combat_loader.py`
- `server/tests/unit/commands/test_assist_wiring.py`
- `server/tests/unit/commands/test_combat_handler.py`
- `server/tests/unit/commands/test_combat_loader.py`
- `server/tests/unit/commands/test_protect_wiring.py`

## Audit Trail

- EXTRACTED: 238 (87%)
- INFERRED: 36 (13%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*