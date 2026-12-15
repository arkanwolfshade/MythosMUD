# HealthMonitor

> 81 nodes

## Key Concepts

- **HealthMonitor** (23 connections) — `server/realtime/monitoring/health_monitor.py`
- **TrackedTaskManager** (22 connections) — `server/app/tracked_task_manager.py`
- **get_global_tracked_manager()** (19 connections) — `server/app/tracked_task_manager.py`
- **test_tracked_task_manager.py** (19 connections) — `server/tests/unit/app/test_tracked_task_manager.py`
- **tracked_task_manager.py** (15 connections) — `server/app/tracked_task_manager.py`
- **UUID** (10 connections)
- **._process_single_connection()** (8 connections) — `server/realtime/monitoring/health_monitor.py`
- **asyncio** (8 connections)
- **.check_all_connections_health()** (6 connections) — `server/realtime/monitoring/health_monitor.py`
- **.check_player_connection_health()** (6 connections) — `server/realtime/monitoring/health_monitor.py`
- **._send_room_message()** (6 connections) — `server/realtime/npc_event_handlers.py`
- **memory_leak_prevention_channel_start_session()** (5 connections) — `server/app/tracked_task_manager.py`
- **.create_supervised_task()** (5 connections) — `server/app/tracked_task_manager.py`
- **.create_tracked_task()** (5 connections) — `server/app/tracked_task_manager.py`
- **._check_single_websocket_health()** (5 connections) — `server/realtime/monitoring/health_monitor.py`
- **.periodic_health_check_task()** (5 connections) — `server/realtime/monitoring/health_monitor.py`
- **.start_periodic_checks()** (5 connections) — `server/realtime/monitoring/health_monitor.py`
- **patch_asyncio_create_task_with_tracking()** (4 connections) — `server/app/tracked_task_manager.py`
- **reset_global_tracked_manager()** (4 connections) — `server/app/tracked_task_manager.py`
- **._cleanup_stale_connections()** (4 connections) — `server/realtime/monitoring/health_monitor.py`
- **._determine_overall_health()** (4 connections) — `server/realtime/monitoring/health_monitor.py`
- **._find_player_id_for_cleanup()** (4 connections) — `server/realtime/monitoring/health_monitor.py`
- **._wait_for_task_cancellation()** (4 connections) — `server/realtime/monitoring/health_monitor.py`
- **Any** (4 connections)
- **.__init__()** (3 connections) — `server/app/tracked_task_manager.py`
- *... and 56 more nodes in this community*

## Relationships

- [enhanced_logging_config.py](enhanced_logging_config.py.md) (12 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (3 shared connections)
- [TaskRegistry](TaskRegistry.md) (3 shared connections)
- [test_health_monitor.py](test_health_monitor.py.md) (3 shared connections)
- [MemoryThresholdMonitor](MemoryThresholdMonitor.md) (3 shared connections)
- [PeriodicOrphanAuditor](PeriodicOrphanAuditor.md) (3 shared connections)
- [NpcDisposition](NpcDisposition.md) (3 shared connections)
- [event_handler.py](event_handler.py.md) (2 shared connections)
- [GameTickService](GameTickService.md) (1 shared connections)
- [AttributeError](AttributeError.md) (1 shared connections)

## Source Files

- `server/app/tracked_task_manager.py`
- `server/realtime/monitoring/health_monitor.py`
- `server/realtime/npc_event_handlers.py`
- `server/tests/unit/app/test_tracked_task_manager.py`

## Audit Trail

- EXTRACTED: 155 (94%)
- INFERRED: 10 (6%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*