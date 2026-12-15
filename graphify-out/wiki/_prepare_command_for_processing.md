# _prepare_command_for_processing

> 63 nodes

## Key Concepts

- **should_treat_as_emote()** (17 connections) — `server/command_handler/command_input.py`
- **command_input.py** (14 connections) — `server/command_handler/command_input.py`
- **TestCommandNormalization** (12 connections) — `server/tests/unit/commands/test_command_input.py`
- **normalize_command()** (12 connections) — `server/command_handler/command_input.py`
- **command_execution_request.py** (12 connections) — `server/command_handler/command_execution_request.py`
- **TestEmoteDetection** (10 connections) — `server/tests/unit/commands/test_command_input.py`
- **clean_command_input()** (10 connections) — `server/command_handler/command_input.py`
- **_is_predefined_emote()** (10 connections) — `server/command_handler/command_input.py`
- **command_handler/__init__.py** (10 connections) — `server/command_handler/__init__.py`
- **test_command_input.py** (9 connections) — `server/tests/unit/commands/test_command_input.py`
- **_mock_request()** (6 connections) — `server/tests/unit/commands/test_command_input.py`
- **.test_is_predefined_emote_false()** (4 connections) — `server/tests/unit/commands/test_command_input.py`
- **.test_is_predefined_emote_handles_error()** (4 connections) — `server/tests/unit/commands/test_command_input.py`
- **.test_is_predefined_emote_no_emote_service()** (4 connections) — `server/tests/unit/commands/test_command_input.py`
- **.test_is_predefined_emote_true()** (4 connections) — `server/tests/unit/commands/test_command_input.py`
- **test_a_combat_verb_is_never_mistaken_for_an_emote()** (3 connections) — `server/tests/unit/commands/test_assist_wiring.py`
- **.test_clean_command_input_basic()** (3 connections) — `server/tests/unit/commands/test_command_input.py`
- **.test_clean_command_input_leading_trailing_whitespace()** (3 connections) — `server/tests/unit/commands/test_command_input.py`
- **.test_clean_command_input_multiple_spaces()** (3 connections) — `server/tests/unit/commands/test_command_input.py`
- **.test_clean_command_input_tabs()** (3 connections) — `server/tests/unit/commands/test_command_input.py`
- **.test_normalize_command_empty()** (3 connections) — `server/tests/unit/commands/test_command_input.py`
- **.test_normalize_command_no_slash()** (3 connections) — `server/tests/unit/commands/test_command_input.py`
- **.test_normalize_command_slash_only()** (3 connections) — `server/tests/unit/commands/test_command_input.py`
- **.test_normalize_command_slash_with_spaces()** (3 connections) — `server/tests/unit/commands/test_command_input.py`
- **.test_normalize_command_whitespace_only()** (3 connections) — `server/tests/unit/commands/test_command_input.py`
- *... and 38 more nodes in this community*

## Relationships

- [command_handler_unified.py](command_handler_unified.py.md) (8 shared connections)
- [command_parser.py](command_parser.py.md) (6 shared connections)
- [help_content.py](help_content.py.md) (3 shared connections)
- [WebSocketRequestContext](WebSocketRequestContext.md) (3 shared connections)
- [test_command_validation.py](test_command_validation.py.md) (3 shared connections)
- [command_guards.py](command_guards.py.md) (3 shared connections)
- [test_security_validator.py](test_security_validator.py.md) (3 shared connections)
- [AliasGraph](AliasGraph.md) (2 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (2 shared connections)

## Source Files

- `server/command_handler/__init__.py`
- `server/command_handler/command_execution_request.py`
- `server/command_handler/command_input.py`
- `server/tests/unit/commands/test_assist_wiring.py`
- `server/tests/unit/commands/test_command_input.py`
- `server/tests/unit/commands/test_protect_wiring.py`

## Audit Trail

- EXTRACTED: 126 (100%)
- INFERRED: 0 (0%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*