# PlayerSnapshot

> 84 nodes

## Key Concepts

- **PlayerSnapshot** (506 connections) — `server/models/player_snapshot.py`
- **inventory_put_command.py** (25 connections) — `server/commands/inventory_put_command.py`
- **test_inventory_put_command.py** (25 connections) — `server/tests/unit/commands/test_inventory_put_command.py`
- **handle_put_command()** (16 connections) — `server/commands/inventory_put_command.py`
- **_put_transfer_finish()** (15 connections) — `server/commands/inventory_put_command.py`
- **.get_stats()** (14 connections) — `server/models/player_snapshot.py`
- **_put_resolve_container_id()** (13 connections) — `server/commands/inventory_put_command.py`
- **asyncio** (13 connections)
- **_put_run_validated()** (10 connections) — `server/commands/inventory_put_command.py`
- **stats_int()** (10 connections) — `server/models/player_snapshot.py`
- **PutCommandRuntime** (7 connections) — `server/commands/inventory_put_command.py`
- **PutValidatedWork** (7 connections) — `server/commands/inventory_put_command.py`
- **test_put_run_validated_container_error()** (7 connections) — `server/tests/unit/commands/test_inventory_put_command.py`
- **test_put_run_validated_success()** (7 connections) — `server/tests/unit/commands/test_inventory_put_command.py`
- **HealthPersistence** (6 connections) — `server/services/player_health_service.py`
- **._apply()** (6 connections) — `server/models/player_snapshot.py`
- **LucidityPersistence** (5 connections) — `server/game/magic/spell_costs.py`
- **.apply_dp_change()** (5 connections) — `server/models/player_snapshot.py`
- **.apply_dp_decay()** (5 connections) — `server/models/player_snapshot.py`
- **.apply_stat_changes()** (5 connections) — `server/models/player_snapshot.py`
- **.restore_to_full_health()** (5 connections) — `server/models/player_snapshot.py`
- **test_handle_put_command_success()** (5 connections) — `server/tests/unit/commands/test_inventory_put_command.py`
- **test_handle_put_command_validation_error()** (5 connections) — `server/tests/unit/commands/test_inventory_put_command.py`
- **test_put_resolve_container_missing_id()** (5 connections) — `server/tests/unit/commands/test_inventory_put_command.py`
- **test_put_resolve_container_not_found()** (5 connections) — `server/tests/unit/commands/test_inventory_put_command.py`
- *... and 59 more nodes in this community*

## Relationships

- [test_player_snapshot.py](test_player_snapshot.py.md) (39 shared connections)
- [inventory_command_helpers.py](inventory_command_helpers.py.md) (24 shared connections)
- [player_snapshot.py](player_snapshot.py.md) (23 shared connections)
- [AsyncPersistenceLayer](AsyncPersistenceLayer.md) (18 shared connections)
- [PlayerRepository](PlayerRepository.md) (15 shared connections)
- [RegistryPlayerReader](RegistryPlayerReader.md) (14 shared connections)
- [object](object.md) (14 shared connections)
- [test_player_presence_tracker.py](test_player_presence_tracker.py.md) (14 shared connections)
- [command_result_text](command_result_text.md) (14 shared connections)
- [PlayerRepositoryProtocol](PlayerRepositoryProtocol.md) (13 shared connections)
- [test_passive_lucidity_flux_service.py](test_passive_lucidity_flux_service.py.md) (13 shared connections)
- [UUID](UUID.md) (12 shared connections)

## Source Files

- `server/commands/inventory_put_command.py`
- `server/game/magic/spell_costs.py`
- `server/models/player_snapshot.py`
- `server/services/player_health_service.py`
- `server/tests/unit/commands/test_inventory_put_command.py`

## Audit Trail

- EXTRACTED: 569 (82%)
- INFERRED: 123 (18%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*