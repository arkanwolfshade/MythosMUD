# test_lifespan_shutdown.py

> 46 nodes

## Key Concepts

- **test_lifespan_shutdown.py** (34 connections) — `server/tests/unit/app/test_lifespan_shutdown.py`
- **lifespan_shutdown.py** (19 connections) — `server/app/lifespan_shutdown.py`
- **asyncio** (18 connections)
- **shutdown_services()** (16 connections) — `server/app/lifespan_shutdown.py`
- **FastAPI** (9 connections)
- **_shutdown_nats_handler()** (8 connections) — `server/app/lifespan_shutdown.py`
- **_shutdown_task_registry()** (8 connections) — `server/app/lifespan_shutdown.py`
- **_flush_live_instances()** (7 connections) — `server/app/lifespan_shutdown.py`
- **_flush_player_registry()** (7 connections) — `server/app/lifespan_shutdown.py`
- **_shutdown_connection_manager()** (7 connections) — `server/app/lifespan_shutdown.py`
- **_shutdown_event_bus()** (7 connections) — `server/app/lifespan_shutdown.py`
- **_shutdown_mythos_chronicle()** (6 connections) — `server/app/lifespan_shutdown.py`
- **_shutdown_mythos_tick_scheduler()** (6 connections) — `server/app/lifespan_shutdown.py`
- **FastAPI** (5 connections)
- **test_flush_live_instances_tolerates_missing_service_and_errors()** (4 connections) — `server/tests/unit/app/test_lifespan_shutdown.py`
- **test_flush_player_registry_tolerates_missing_registry_and_errors()** (4 connections) — `server/tests/unit/app/test_lifespan_shutdown.py`
- **test_shutdown_connection_manager()** (4 connections) — `server/tests/unit/app/test_lifespan_shutdown.py`
- **test_shutdown_connection_manager_handles_errors()** (4 connections) — `server/tests/unit/app/test_lifespan_shutdown.py`
- **test_shutdown_mythos_tick_scheduler()** (4 connections) — `server/tests/unit/app/test_lifespan_shutdown.py`
- **test_shutdown_nats_handler_from_app_state()** (4 connections) — `server/tests/unit/app/test_lifespan_shutdown.py`
- **test_shutdown_nats_handler_from_container()** (4 connections) — `server/tests/unit/app/test_lifespan_shutdown.py`
- **test_shutdown_nats_handler_missing()** (4 connections) — `server/tests/unit/app/test_lifespan_shutdown.py`
- **test_shutdown_services_orchestrates_all()** (4 connections) — `server/tests/unit/app/test_lifespan_shutdown.py`
- **mock_app()** (3 connections) — `server/tests/unit/app/test_lifespan_shutdown.py`
- **test_flush_live_instances_flushes_all()** (3 connections) — `server/tests/unit/app/test_lifespan_shutdown.py`
- *... and 21 more nodes in this community*

## Relationships

- [ApplicationContainer](ApplicationContainer.md) (6 shared connections)
- [DatabaseError](DatabaseError.md) (6 shared connections)
- [lifespan.py](lifespan.py.md) (3 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (1 shared connections)
- [MythosTickScheduler](MythosTickScheduler.md) (1 shared connections)
- [NATSMessageHandler](NATSMessageHandler.md) (1 shared connections)

## Source Files

- `server/app/lifespan_shutdown.py`
- `server/tests/unit/app/test_lifespan_shutdown.py`

## Audit Trail

- EXTRACTED: 126 (98%)
- INFERRED: 2 (2%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*