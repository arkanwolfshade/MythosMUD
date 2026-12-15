# PlayerAggregate

> 299 nodes

## Key Concepts

- **PlayerAggregate** (111 connections) — `server/game/player_registry/aggregate.py`
- **player_registry.py** (107 connections) — `server/tests/fixtures/shared/player_registry.py`
- **server/game/player_registry/__init__.py** (94 connections) — `server/game/player_registry/__init__.py`
- **LucidityData** (78 connections) — `server/game/player_registry/player_lucidity.py`
- **DbSession** (63 connections) — `server/game/player_registry/part.py`
- **aggregate()** (49 connections) — `server/tests/fixtures/shared/player_registry.py`
- **registry.py** (40 connections) — `server/game/player_registry/registry.py`
- **aggregate.py** (37 connections) — `server/game/player_registry/aggregate.py`
- **Part** (35 connections) — `server/game/player_registry/part.py`
- **PlayerCooldownsPart** (35 connections) — `server/game/player_registry/player_cooldowns.py`
- **load_player_aggregate()** (33 connections) — `server/game/player_registry/registry.py`
- **PlayerLucidityPart** (31 connections) — `server/game/player_registry/player_lucidity.py`
- **PlayerExposurePart** (26 connections) — `server/game/player_registry/player_exposure.py`
- **PlayerInventoryPart** (26 connections) — `server/game/player_registry/player_inventory.py`
- **test_player_cooldowns.py** (25 connections) — `server/tests/unit/game/player_registry/test_player_cooldowns.py`
- **player_row.py** (24 connections) — `server/game/player_registry/player_row.py`
- **ground_commands_test_support.py** (24 connections) — `server/tests/unit/commands/ground_commands_test_support.py`
- **PlayerLedgerPart** (21 connections) — `server/game/player_registry/player_ledger.py`
- **test_player_lucidity.py** (21 connections) — `server/tests/unit/game/player_registry/test_player_lucidity.py`
- **part.py** (18 connections) — `server/game/player_registry/part.py`
- **player_quests.py** (18 connections) — `server/game/player_registry/player_quests.py`
- **player_inventory.py** (17 connections) — `server/game/player_registry/player_inventory.py`
- **player_lucidity.py** (17 connections) — `server/game/player_registry/player_lucidity.py`
- **player_registry/player_effects.py** (16 connections) — `server/game/player_registry/player_effects.py`
- **Exposure** (14 connections) — `server/game/player_registry/player_exposure.py`
- *... and 274 more nodes in this community*

## Relationships

- [PlayerEffectsPart](PlayerEffectsPart.md) (37 shared connections)
- [PlayerQuestsPart](PlayerQuestsPart.md) (35 shared connections)
- [PlayerRegistry](PlayerRegistry.md) (34 shared connections)
- [PlayerRowPart](PlayerRowPart.md) (30 shared connections)
- [FakeDatabase](FakeDatabase.md) (21 shared connections)
- [player_snapshot.py](player_snapshot.py.md) (16 shared connections)
- [test_container_transfers.py](test_container_transfers.py.md) (15 shared connections)
- [MovementService](MovementService.md) (14 shared connections)
- [LucidityService](LucidityService.md) (14 shared connections)
- [test_first_exposure.py](test_first_exposure.py.md) (13 shared connections)
- [LucidityHarness](LucidityHarness.md) (11 shared connections)
- [test_passive_lucidity_flux_service.py](test_passive_lucidity_flux_service.py.md) (11 shared connections)

## Source Files

- `server/constants/lucidity.py`
- `server/game/player_registry/__init__.py`
- `server/game/player_registry/aggregate.py`
- `server/game/player_registry/part.py`
- `server/game/player_registry/player_cooldowns.py`
- `server/game/player_registry/player_effects.py`
- `server/game/player_registry/player_exposure.py`
- `server/game/player_registry/player_inventory.py`
- `server/game/player_registry/player_ledger.py`
- `server/game/player_registry/player_lucidity.py`
- `server/game/player_registry/player_quests.py`
- `server/game/player_registry/player_row.py`
- `server/game/player_registry/registry.py`
- `server/tests/fixtures/shared/player_registry.py`
- `server/tests/unit/commands/ground_commands_test_support.py`
- `server/tests/unit/game/player_registry/fakes.py`
- `server/tests/unit/game/player_registry/test_player_cooldowns.py`
- `server/tests/unit/game/player_registry/test_player_effects.py`
- `server/tests/unit/game/player_registry/test_player_ledger.py`
- `server/tests/unit/game/player_registry/test_player_lucidity.py`

## Audit Trail

- EXTRACTED: 1071 (96%)
- INFERRED: 50 (4%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*