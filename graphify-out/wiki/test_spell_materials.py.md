# test_spell_materials.py

> 24 nodes

## Key Concepts

- **test_spell_materials.py** (28 connections) — `server/tests/unit/game/magic/test_spell_materials.py`
- **_registered()** (12 connections) — `server/tests/unit/game/magic/test_spell_materials.py`
- **_spell()** (11 connections) — `server/tests/unit/game/magic/test_spell_materials.py`
- **SpellMaterial** (11 connections)
- **asyncio** (9 connections)
- **test_consume_materials_decrements_quantity_and_commits_it()** (8 connections) — `server/tests/unit/game/magic/test_spell_materials.py`
- **test_consume_materials_missing_one_takes_none()** (6 connections) — `server/tests/unit/game/magic/test_spell_materials.py`
- **test_consume_materials_non_consumed_keeps_item_and_writes_nothing()** (6 connections) — `server/tests/unit/game/magic/test_spell_materials.py`
- **test_consume_materials_player_not_found()** (5 connections) — `server/tests/unit/game/magic/test_spell_materials.py`
- **_herb()** (4 connections) — `server/tests/unit/game/magic/test_spell_materials.py`
- **test_check_materials_all_present()** (4 connections) — `server/tests/unit/game/magic/test_spell_materials.py`
- **test_check_materials_missing_player()** (4 connections) — `server/tests/unit/game/magic/test_spell_materials.py`
- **test_check_materials_reports_missing()** (4 connections) — `server/tests/unit/game/magic/test_spell_materials.py`
- **_committed_carried()** (3 connections) — `server/tests/unit/game/magic/test_spell_materials.py`
- **materials_service()** (3 connections) — `server/tests/unit/game/magic/test_spell_materials.py`
- **test_check_materials_empty_spell()** (3 connections) — `server/tests/unit/game/magic/test_spell_materials.py`
- **test_consume_materials_no_materials()** (3 connections) — `server/tests/unit/game/magic/test_spell_materials.py`
- **player_service()** (2 connections) — `server/tests/unit/game/magic/test_spell_materials.py`
- **test_process_material_requirement_skips_processed_index()** (2 connections) — `server/tests/unit/game/magic/test_spell_materials.py`
- **fixture** (2 connections)
- **UUID** (2 connections)
- **Unit tests for spell material checking and consumption.** (1 connections) — `server/tests/unit/game/magic/test_spell_materials.py`
- **ADR-029 step 4c-i: the live inventory, one registry unit, no full-row save.** (1 connections) — `server/tests/unit/game/magic/test_spell_materials.py`
- **A materials service over a real registry; ``carried=None`` means there is no…** (1 connections) — `server/tests/unit/game/magic/test_spell_materials.py`

## Relationships

- [FakeDatabase](FakeDatabase.md) (5 shared connections)
- [PlayerAggregate](PlayerAggregate.md) (5 shared connections)
- [player_service.py](player_service.py.md) (4 shared connections)
- [PlayerRegistry](PlayerRegistry.md) (2 shared connections)
- [MagicService](MagicService.md) (2 shared connections)
- [SpellEffectType](SpellEffectType.md) (1 shared connections)

## Source Files

- `server/tests/unit/game/magic/test_spell_materials.py`

## Audit Trail

- EXTRACTED: 74 (96%)
- INFERRED: 3 (4%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*