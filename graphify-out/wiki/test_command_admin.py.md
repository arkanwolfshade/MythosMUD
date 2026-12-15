# test_command_admin.py

> 113 nodes

## Key Concepts

- **test_command_admin.py** (42 connections) — `server/tests/unit/models/test_command_admin.py`
- **validate_player_name()** (29 connections) — `server/validators/security_validator.py`
- **SummonCommand** (20 connections) — `server/models/command_admin.py`
- **TeleportCommand** (18 connections) — `server/models/command_admin.py`
- **command_admin.py** (14 connections) — `server/models/command_admin.py`
- **GotoCommand** (12 connections) — `server/models/command_admin.py`
- **NPCCommand** (12 connections) — `server/models/command_admin.py`
- **ShutdownCommand** (11 connections) — `server/models/command_admin.py`
- **.validate_direction_field()** (5 connections) — `server/models/command_admin.py`
- **.validate_player_name_field()** (4 connections) — `server/models/command_admin.py`
- **.validate_prototype_id()** (4 connections) — `server/models/command_admin.py`
- **.validate_player_name_field()** (4 connections) — `server/models/command_admin.py`
- **.validate_target_player()** (4 connections) — `server/models/command_player_state.py`
- **.validate_modifier()** (4 connections) — `server/models/command_player_state.py`
- **test_teleport_command_validate_direction_valid()** (4 connections) — `server/tests/unit/models/test_command_admin.py`
- **test_teleport_command_with_direction()** (4 connections) — `server/tests/unit/models/test_command_admin.py`
- **field_validator** (4 connections)
- **test_goto_command_player_name_max_length()** (3 connections) — `server/tests/unit/models/test_command_admin.py`
- **test_goto_command_player_name_min_length()** (3 connections) — `server/tests/unit/models/test_command_admin.py`
- **test_goto_command_required_fields()** (3 connections) — `server/tests/unit/models/test_command_admin.py`
- **test_goto_command_validate_player_name_calls_validator()** (3 connections) — `server/tests/unit/models/test_command_admin.py`
- **test_npc_command_default_values()** (3 connections) — `server/tests/unit/models/test_command_admin.py`
- **test_npc_command_subcommand_max_length()** (3 connections) — `server/tests/unit/models/test_command_admin.py`
- **test_npc_command_subcommand_min_length()** (3 connections) — `server/tests/unit/models/test_command_admin.py`
- **test_npc_command_with_args()** (3 connections) — `server/tests/unit/models/test_command_admin.py`
- *... and 88 more nodes in this community*

## Relationships

- [BaseCommand](BaseCommand.md) (24 shared connections)
- [test_security_validator.py](test_security_validator.py.md) (14 shared connections)
- [rooms.py](rooms.py.md) (6 shared connections)
- [UtilityCommandFactory](UtilityCommandFactory.md) (5 shared connections)
- [ValueError](ValueError.md) (5 shared connections)
- [test_command_moderation.py](test_command_moderation.py.md) (5 shared connections)
- [player_search_service.py](player_search_service.py.md) (1 shared connections)
- [players/__init__.py](players-__init__.py.md) (1 shared connections)

## Source Files

- `server/models/command_admin.py`
- `server/models/command_player_state.py`
- `server/tests/unit/models/test_command_admin.py`
- `server/tests/unit/validators/test_security_validator.py`
- `server/validators/security_validator.py`

## Audit Trail

- EXTRACTED: 208 (94%)
- INFERRED: 13 (6%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*