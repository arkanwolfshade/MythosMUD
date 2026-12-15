# test_process_player_turn_fallback_to_basic_unarmed_damage_when_no_player_from_persistence

> 7 nodes

## Key Concepts

- **test_process_player_turn_fallback_to_basic_unarmed_damage_when_no_player_from_persistence()** (7 connections) — `server/tests/unit/services/test_combat_turn_processor.py`
- **test_process_player_turn_fallback_to_basic_unarmed_damage_when_no_app()** (6 connections) — `server/tests/unit/services/test_combat_turn_processor.py`
- **_mock_config_app_player_persistence_none()** (3 connections) — `server/tests/unit/services/test_combat_turn_processor.py`
- **MonkeyPatch** (2 connections)
- **get_config() mock: app resolves but player persistence returns no row.** (1 connections) — `server/tests/unit/services/test_combat_turn_processor.py`
- **When config has no _app_instance, process_attack is called with…** (1 connections) — `server/tests/unit/services/test_combat_turn_processor.py`
- **When player_service.get_player_by_id returns None, process_attack uses…** (1 connections) — `server/tests/unit/services/test_combat_turn_processor.py`

## Relationships

- [test_combat_turn_processor.py](test_combat_turn_processor.py.md) (7 shared connections)
- [CombatTurnProcessor](CombatTurnProcessor.md) (2 shared connections)

## Source Files

- `server/tests/unit/services/test_combat_turn_processor.py`

## Audit Trail

- EXTRACTED: 13 (87%)
- INFERRED: 2 (13%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*