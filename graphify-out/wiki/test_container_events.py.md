# test_container_events.py

> 124 nodes

## Key Concepts

- **test_container_events.py** (24 connections) — `server/tests/unit/api/test_container_events.py`
- **asyncio** (20 connections)
- **container_events.py** (18 connections) — `server/api/container_events.py`
- **ConnectionManager** (18 connections)
- **TransferContainerRequest** (16 connections) — `server/api/container_models.py`
- **container_models.py** (16 connections) — `server/api/container_models.py`
- **emit_transfer_event()** (15 connections) — `server/api/container_events.py`
- **emit_close_container_event()** (14 connections) — `server/api/container_events.py`
- **emit_container_opened_events()** (14 connections) — `server/api/container_events.py`
- **emit_loot_all_event()** (14 connections) — `server/api/container_events.py`
- **test_container_events_loot.py** (13 connections) — `server/tests/unit/api/test_container_events_loot.py`
- **TestEmitTransferEvent** (12 connections) — `server/tests/unit/api/test_container_events.py`
- **TestEmitCloseContainerEvent** (11 connections) — `server/tests/unit/api/test_container_events.py`
- **_assert_warning_once()** (10 connections) — `server/tests/unit/api/test_container_events.py`
- **test_container_models.py** (10 connections) — `server/tests/unit/api/test_container_models.py`
- **TestEmitContainerOpenedEvents** (9 connections) — `server/tests/unit/api/test_container_events.py`
- **TestEmitLootAllEvent** (8 connections) — `server/tests/unit/api/test_container_events_loot.py`
- **.test_emit_loot_all_event_emission_error()** (8 connections) — `server/tests/unit/api/test_container_events_loot.py`
- **.test_emit_loot_all_event_logs_the_count_it_is_given()** (8 connections) — `server/tests/unit/api/test_container_events_loot.py`
- **.test_emit_transfer_event_emission_error()** (8 connections) — `server/tests/unit/api/test_container_events.py`
- **.test_emit_transfer_event_passes_updated_container()** (8 connections) — `server/tests/unit/api/test_container_events.py`
- **.test_emit_transfer_event_success()** (7 connections) — `server/tests/unit/api/test_container_events.py`
- **.test_emit_transfer_event_validation_error()** (7 connections) — `server/tests/unit/api/test_container_events.py`
- **TestEmitTransferEventDirections** (6 connections) — `server/tests/unit/api/test_container_events.py`
- **.test_emit_loot_all_event_success()** (6 connections) — `server/tests/unit/api/test_container_events_loot.py`
- *... and 99 more nodes in this community*

## Relationships

- [ContainerComponent](ContainerComponent.md) (17 shared connections)
- [container_endpoints_basic.py](container_endpoints_basic.py.md) (14 shared connections)
- [ConnectionManager](ConnectionManager.md) (11 shared connections)
- [test_message_handlers.py](test_message_handlers.py.md) (7 shared connections)
- [AsyncPersistenceLayer](AsyncPersistenceLayer.md) (4 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (4 shared connections)
- [test_player_event_handlers_respawn.py](test_player_event_handlers_respawn.py.md) (2 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (2 shared connections)
- [dialogue_definitions_api.py](dialogue_definitions_api.py.md) (2 shared connections)
- [ValueError](ValueError.md) (1 shared connections)
- [test_container_endpoints_loot.py](test_container_endpoints_loot.py.md) (1 shared connections)

## Source Files

- `server/api/container_events.py`
- `server/api/container_models.py`
- `server/tests/unit/api/test_container_events.py`
- `server/tests/unit/api/test_container_events_loot.py`
- `server/tests/unit/api/test_container_models.py`

## Audit Trail

- EXTRACTED: 285 (93%)
- INFERRED: 21 (7%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*