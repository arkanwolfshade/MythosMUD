# test_aggression.py

> 24 nodes

## Key Concepts

- **int_coercion.py** (29 connections) — `server/utils/int_coercion.py`
- **coerce_int()** (16 connections) — `server/utils/int_coercion.py`
- **test_aggression.py** (15 connections) — `server/tests/unit/schemas/test_aggression.py`
- **parse_aggression_level()** (8 connections) — `server/schemas/combat/aggression.py`
- **aggression.py** (8 connections) — `server/schemas/combat/aggression.py`
- **inventory_command_coercion.py** (6 connections) — `server/commands/inventory_command_coercion.py`
- **parametrize** (5 connections)
- **test_admin_model_normalises_to_an_int()** (4 connections) — `server/tests/unit/schemas/test_aggression.py`
- **test_catalog_names_land_on_the_ends_of_the_threat_scale()** (4 connections) — `server/tests/unit/schemas/test_aggression.py`
- **test_parse_aggression_level()** (4 connections) — `server/tests/unit/schemas/test_aggression.py`
- **test_admin_model_still_rejects_bad_levels()** (3 connections) — `server/tests/unit/schemas/test_aggression.py`
- **test_combat_schema_accepts_both_spellings()** (3 connections) — `server/tests/unit/schemas/test_aggression.py`
- **test_combat_schema_rejects_everything_else()** (3 connections) — `server/tests/unit/schemas/test_aggression.py`
- **_int_from_decimal_string()** (2 connections) — `server/utils/int_coercion.py`
- **_int_from_float_safe()** (2 connections) — `server/utils/int_coercion.py`
- **Parse numeric fields from object-typed JSON command payloads.** (1 connections) — `server/commands/inventory_command_coercion.py`
- **NPC ``behavior_config["aggression_level"]``: one contract, two spellings…** (1 connections) — `server/schemas/combat/aggression.py`
- **Resolve a stored ``aggression_level`` to an int 0-10, or None when unset or…** (1 connections) — `server/schemas/combat/aggression.py`
- **#999: NPC aggression_level is one contract (int 0-10, or the catalog names…** (1 connections) — `server/tests/unit/schemas/test_aggression.py`
- **Names map to the ends of the 0-10 scale, numbers are clamped, anything…** (1 connections) — `server/tests/unit/schemas/test_aggression.py`
- **aggressive is full threat (same as unset); passive is the damped end.** (1 connections) — `server/tests/unit/schemas/test_aggression.py`
- **A catalog NPC (string level) loads through the admin model and is reported as…** (1 connections) — `server/tests/unit/schemas/test_aggression.py`
- **Coerce object-shaped JSON/JSONB values to int (commands, models, stats).** (1 connections) — `server/utils/int_coercion.py`
- **Parse integer fields from object-typed JSON/JSONB payloads. Non-numeric strings…** (1 connections) — `server/utils/int_coercion.py`

## Relationships

- [test_npc_definitions_api.py](test_npc_definitions_api.py.md) (5 shared connections)
- [migrate_combat_data.py](migrate_combat_data.py.md) (5 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (4 shared connections)
- [NPCCombatDataProvider](NPCCombatDataProvider.md) (3 shared connections)
- [aggro_threat.py](aggro_threat.py.md) (3 shared connections)
- [look_container.py](look_container.py.md) (3 shared connections)
- [test_container_persistence_extended_row_helpers.py](test_container_persistence_extended_row_helpers.py.md) (3 shared connections)
- [player_snapshot.py](player_snapshot.py.md) (3 shared connections)
- [inventory_command_helpers.py](inventory_command_helpers.py.md) (2 shared connections)
- [game_tick_status_effects.py](game_tick_status_effects.py.md) (2 shared connections)
- [player_service.py](player_service.py.md) (2 shared connections)
- [LucidityService](LucidityService.md) (2 shared connections)

## Source Files

- `server/commands/inventory_command_coercion.py`
- `server/schemas/combat/aggression.py`
- `server/tests/unit/schemas/test_aggression.py`
- `server/utils/int_coercion.py`

## Audit Trail

- EXTRACTED: 84 (98%)
- INFERRED: 2 (2%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*