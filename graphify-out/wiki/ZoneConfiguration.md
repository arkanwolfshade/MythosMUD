# ZoneConfiguration

> 208 nodes

## Key Concepts

- **ZoneConfiguration** (54 connections) — `server/npc/zone_configuration.py`
- **NPCSpawnRule** (47 connections) — `server/models/npc.py`
- **test_zone_config_loader.py** (35 connections) — `server/tests/unit/npc/test_zone_config_loader.py`
- **should_spawn_npc()** (24 connections) — `server/npc/spawn_validator.py`
- **test_spawn_validator.py** (24 connections) — `server/tests/unit/npc/test_spawn_validator.py`
- **test_zone_configuration.py** (23 connections) — `server/tests/unit/npc/test_zone_configuration.py`
- **zone_config_loader.py** (22 connections) — `server/npc/zone_config_loader.py`
- **async_load_zone_configurations()** (14 connections) — `server/npc/zone_config_loader.py`
- **process_zone_rows()** (14 connections) — `server/npc/zone_config_loader.py`
- **spawn_validator.py** (14 connections) — `server/npc/spawn_validator.py`
- **_empty_zone_load_result()** (13 connections) — `server/tests/unit/npc/test_zone_config_loader.py`
- **parse_json_field()** (11 connections) — `server/npc/zone_config_loader.py`
- **zone_configuration.py** (11 connections) — `server/npc/zone_configuration.py`
- **asyncio** (11 connections)
- **_store_subzone_row()** (10 connections) — `server/npc/zone_config_loader.py`
- **ZoneLoadResult** (9 connections) — `server/npc/zone_config_loader.py`
- **extract_zone_name()** (9 connections) — `server/npc/zone_config_loader.py`
- **load_zone_configurations()** (9 connections) — `server/npc/zone_config_loader.py`
- **process_subzone_rows()** (9 connections) — `server/npc/zone_config_loader.py`
- **_try_spawn_rules()** (8 connections) — `server/npc/spawn_validator.py`
- **ZoneConfigurationData** (7 connections) — `server/npc/zone_configuration.py`
- **._check_dict_condition()** (6 connections) — `server/models/npc.py`
- **._spawn_value_allows_spawn()** (6 connections) — `server/models/npc.py`
- **_spawn_rule_passes()** (6 connections) — `server/npc/spawn_validator.py`
- **._calculate_spawn_priority()** (6 connections) — `server/npc/spawning_service.py`
- *... and 183 more nodes in this community*

## Relationships

- [event_types.py](event_types.py.md) (29 shared connections)
- [NPCSpawnRule](NPCSpawnRule.md) (28 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (5 shared connections)
- [test_rate_overrides.py](test_rate_overrides.py.md) (2 shared connections)
- [test_npc_definitions_api.py](test_npc_definitions_api.py.md) (1 shared connections)
- [server/models/__init__.py](server-models-__init__.py.md) (1 shared connections)
- [test_npc_service.py](test_npc_service.py.md) (1 shared connections)
- [models/user.py](models-user.py.md) (1 shared connections)
- [ValueError](ValueError.md) (1 shared connections)
- [.__init__](__init__.md) (1 shared connections)
- [log_and_raise](log_and_raise.md) (1 shared connections)

## Source Files

- `server/models/npc.py`
- `server/npc/population_control.py`
- `server/npc/spawn_validator.py`
- `server/npc/spawning_service.py`
- `server/npc/zone_config_loader.py`
- `server/npc/zone_configuration.py`
- `server/tests/unit/npc/test_population_control.py`
- `server/tests/unit/npc/test_spawn_validator.py`
- `server/tests/unit/npc/test_zone_config_loader.py`
- `server/tests/unit/npc/test_zone_configuration.py`

## Audit Trail

- EXTRACTED: 417 (97%)
- INFERRED: 15 (3%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*