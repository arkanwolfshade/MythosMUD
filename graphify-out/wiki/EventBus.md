# EventBus

> 294 nodes

## Key Concepts

- **EventBus** (190 connections) — `server/events/event_bus.py`
- **BaseEvent** (89 connections) — `server/events/event_types.py`
- **test_event_bus.py** (59 connections) — `server/tests/unit/events/test_event_bus.py`
- **asyncio** (28 connections)
- **test_event_bus_lifecycle.py** (24 connections) — `server/tests/unit/events/test_event_bus_lifecycle.py`
- **DistributedEventBus** (21 connections) — `server/events/distributed_event_bus.py`
- **MockEventClass** (19 connections) — `server/tests/unit/events/test_event_bus.py`
- **event_serialization.py** (19 connections) — `server/events/event_serialization.py`
- **EventBusProcessingMixin** (18 connections) — `server/events/event_bus_processing.py`
- **NATSEventBusBridge** (18 connections) — `server/events/nats_event_bridge.py`
- **test_distributed_event_bus.py** (15 connections) — `server/tests/unit/events/test_distributed_event_bus.py`
- **deserialize_event()** (14 connections) — `server/events/event_serialization.py`
- **serialize_event()** (14 connections) — `server/events/event_serialization.py`
- **test_event_serialization.py** (14 connections) — `server/tests/unit/events/test_event_serialization.py`
- **nats_event_bridge.py** (13 connections) — `server/events/nats_event_bridge.py`
- **distributed_event_bus.py** (11 connections) — `server/events/distributed_event_bus.py`
- **asyncio** (11 connections)
- **._handle_event_async()** (8 connections) — `server/events/event_bus_processing.py`
- **test_handle_event_async_async_subscriber_error()** (6 connections) — `server/tests/unit/events/test_event_bus.py`
- **test_handle_event_async_sync_subscriber_error()** (6 connections) — `server/tests/unit/events/test_event_bus.py`
- **test_handle_task_result_async_no_error()** (6 connections) — `server/tests/unit/events/test_event_bus.py`
- **test_handle_task_result_async_with_error()** (6 connections) — `server/tests/unit/events/test_event_bus.py`
- **test_inject_queue_full_and_invalid()** (6 connections) — `server/tests/unit/events/test_event_bus.py`
- **test_queue_depth_grows_when_consumer_blocked()** (6 connections) — `server/tests/unit/events/test_event_bus.py`
- **asyncio** (6 connections)
- *... and 269 more nodes in this community*

## Relationships

- [event_types.py](event_types.py.md) (68 shared connections)
- [NPCBase](NPCBase.md) (18 shared connections)
- [test_combat_event_publisher.py](test_combat_event_publisher.py.md) (13 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (10 shared connections)
- [ValueError](ValueError.md) (10 shared connections)
- [NPCLifecycleManager](NPCLifecycleManager.md) (9 shared connections)
- [PartyService](PartyService.md) (6 shared connections)
- [MythosTickScheduler](MythosTickScheduler.md) (6 shared connections)
- [event_handler.py](event_handler.py.md) (5 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (4 shared connections)
- [NPCCombatIntegrationService](NPCCombatIntegrationService.md) (4 shared connections)
- [PlayerStateEventHandler](PlayerStateEventHandler.md) (4 shared connections)

## Source Files

- `server/events/distributed_event_bus.py`
- `server/events/event_bus.py`
- `server/events/event_bus_processing.py`
- `server/events/event_serialization.py`
- `server/events/event_types.py`
- `server/events/nats_event_bridge.py`
- `server/tests/unit/events/test_distributed_event_bus.py`
- `server/tests/unit/events/test_event_bus.py`
- `server/tests/unit/events/test_event_bus_lifecycle.py`
- `server/tests/unit/events/test_event_serialization.py`

## Audit Trail

- EXTRACTED: 578 (80%)
- INFERRED: 142 (20%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*