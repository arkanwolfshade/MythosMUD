# _Request

> 133 nodes

## Key Concepts

- **_Request** (123 connections) — `server/tests/unit/test_integration_cleanup_gate.py`
- **api/monitoring.py** (60 connections) — `server/api/monitoring.py`
- **test_monitoring_endpoints.py** (55 connections) — `server/tests/unit/api/test_monitoring_endpoints.py`
- **monitoring_models.py** (22 connections) — `server/api/monitoring_models.py`
- **BaseModel** (19 connections)
- **asyncio** (15 connections)
- **_resolve_connection_manager_from_request()** (14 connections) — `server/api/monitoring.py`
- **get** (14 connections)
- **get_health_status()** (13 connections) — `server/api/monitoring.py`
- **_request_with_container()** (13 connections) — `server/tests/unit/api/test_monitoring_endpoints.py`
- **movement_monitor.py** (12 connections) — `server/game/movement_monitor.py`
- **get_memory_stats()** (11 connections) — `server/api/monitoring.py`
- **get_movement_metrics()** (11 connections) — `server/api/monitoring.py`
- **_resolve_event_bus_from_request()** (11 connections) — `server/api/monitoring.py`
- **get_movement_monitor()** (11 connections) — `server/game/movement_monitor.py`
- **HealthErrorResponse** (10 connections) — `server/models/health.py`
- **force_memory_cleanup()** (10 connections) — `server/api/monitoring.py`
- **get_connection_health_stats()** (10 connections) — `server/api/monitoring.py`
- **get_dual_connection_stats()** (10 connections) — `server/api/monitoring.py`
- **reset_metrics()** (10 connections) — `server/api/monitoring.py`
- **_resolve_memory_leak_collector_from_request()** (10 connections) — `server/api/monitoring.py`
- **validate_room_integrity()** (10 connections) — `server/api/monitoring.py`
- **resolve_connection_manager()** (10 connections) — `server/realtime/connection_manager.py`
- **get_cache_metrics()** (9 connections) — `server/api/monitoring.py`
- **get_eventbus_metrics()** (9 connections) — `server/api/monitoring.py`
- *... and 108 more nodes in this community*

## Relationships

- [test_monitoring_endpoints.py](test_monitoring_endpoints.py.md) (24 shared connections)
- [TestMonitoringEndpoints](TestMonitoringEndpoints.md) (19 shared connections)
- [models/user.py](models-user.py.md) (19 shared connections)
- [LoggedHTTPException](LoggedHTTPException.md) (19 shared connections)
- [rooms.py](rooms.py.md) (13 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (10 shared connections)
- [RoomService](RoomService.md) (9 shared connections)
- [test_metrics_endpoints.py](test_metrics_endpoints.py.md) (8 shared connections)
- [ErrorType](ErrorType.md) (7 shared connections)
- [test_movement_monitor.py](test_movement_monitor.py.md) (7 shared connections)
- [MovementMonitor](MovementMonitor.md) (7 shared connections)
- [test_npc_definitions_api.py](test_npc_definitions_api.py.md) (6 shared connections)

## Source Files

- `monitoring/webhook-receiver.py`
- `server/api/monitoring.py`
- `server/api/monitoring_models.py`
- `server/game/movement_monitor.py`
- `server/models/health.py`
- `server/realtime/connection_manager.py`
- `server/tests/unit/api/test_monitoring_endpoints.py`
- `server/tests/unit/models/test_health.py`
- `server/tests/unit/test_integration_cleanup_gate.py`

## Audit Trail

- EXTRACTED: 504 (98%)
- INFERRED: 10 (2%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*