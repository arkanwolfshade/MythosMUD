# validate_room_data

> 25 nodes

## Key Concepts

- **validate_room_data()** (17 connections) — `server/world_loader.py`
- **TestValidateRoomData** (11 connections) — `server/tests/unit/test_world_loader.py`
- **test_world_loader.py** (8 connections) — `server/tests/unit/test_world_loader.py`
- **patch** (8 connections)
- **.test_validate_room_data_creates_validator()** (4 connections) — `server/tests/unit/test_world_loader.py`
- **.test_validate_room_data_strict_validation_raises()** (4 connections) — `server/tests/unit/test_world_loader.py`
- **.test_validate_room_data_validation_exception()** (4 connections) — `server/tests/unit/test_world_loader.py`
- **.test_validate_room_data_validation_exception_strict()** (4 connections) — `server/tests/unit/test_world_loader.py`
- **.test_validate_room_data_validation_not_available()** (4 connections) — `server/tests/unit/test_world_loader.py`
- **.test_validate_room_data_validator_creation_fails()** (4 connections) — `server/tests/unit/test_world_loader.py`
- **.test_validate_room_data_with_errors()** (4 connections) — `server/tests/unit/test_world_loader.py`
- **.test_validate_room_data_with_validator()** (4 connections) — `server/tests/unit/test_world_loader.py`
- **Any** (1 connections)
- **SchemaValidator** (1 connections)
- **Unit tests for world loader utility functions. Tests room ID generation,…** (1 connections) — `server/tests/unit/test_world_loader.py`
- **Test validate_room_data() returns empty list when validator creation fails.** (1 connections) — `server/tests/unit/test_world_loader.py`
- **Test validate_room_data() handles validation exception.** (1 connections) — `server/tests/unit/test_world_loader.py`
- **Test validate_room_data() raises in strict mode when validation exception…** (1 connections) — `server/tests/unit/test_world_loader.py`
- **Test validate_room_data() function.** (1 connections) — `server/tests/unit/test_world_loader.py`
- **Test validate_room_data() returns empty list when validation not available.** (1 connections) — `server/tests/unit/test_world_loader.py`
- **Test validate_room_data() with provided validator.** (1 connections) — `server/tests/unit/test_world_loader.py`
- **Test validate_room_data() creates validator when not provided.** (1 connections) — `server/tests/unit/test_world_loader.py`
- **Test validate_room_data() returns validation errors.** (1 connections) — `server/tests/unit/test_world_loader.py`
- **Test validate_room_data() raises exception in strict mode with errors.** (1 connections) — `server/tests/unit/test_world_loader.py`
- **Validate room data against schema if validation is available. Args: room_data:…** (1 connections) — `server/world_loader.py`

## Relationships

- [SchemaValidator](SchemaValidator.md) (4 shared connections)
- [ValidationError](ValidationError.md) (3 shared connections)
- [RoomCacheLoader](RoomCacheLoader.md) (2 shared connections)
- [UtilityCommandFactory](UtilityCommandFactory.md) (1 shared connections)
- [DatabaseError](DatabaseError.md) (1 shared connections)

## Source Files

- `server/tests/unit/test_world_loader.py`
- `server/world_loader.py`

## Audit Trail

- EXTRACTED: 47 (94%)
- INFERRED: 3 (6%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*