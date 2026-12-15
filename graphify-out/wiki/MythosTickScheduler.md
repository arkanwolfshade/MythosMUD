# MythosTickScheduler

> 180 nodes

## Key Concepts

- **MythosTickScheduler** (32 connections) — `server/time/tick_scheduler.py`
- **MythosChronicle** (30 connections) — `server/time/time_service.py`
- **time_service.py** (27 connections) — `server/time/time_service.py`
- **time_event_consumer.py** (25 connections) — `server/time/time_event_consumer.py`
- **game_tick_corpses.py** (24 connections) — `server/app/game_tick_corpses.py`
- **MythosTimeEventConsumer** (22 connections) — `server/time/time_event_consumer.py`
- **test_time_bundle.py** (21 connections) — `server/tests/unit/container/test_time_bundle.py`
- **get_mythos_chronicle()** (18 connections) — `server/time/time_service.py`
- **test_tick_scheduler.py** (18 connections) — `server/tests/unit/time/test_tick_scheduler.py`
- **tick_scheduler.py** (16 connections) — `server/time/tick_scheduler.py`
- **MythosHourTickEvent** (15 connections) — `server/events/event_types.py`
- **datetime** (15 connections)
- **TimeBundle** (14 connections) — `server/container/bundles/time.py`
- **_ensure_utc()** (13 connections) — `server/time/time_service.py`
- **._init_temporal_services()** (10 connections) — `server/container/bundles/time.py`
- **.get_calendar_components()** (10 connections) — `server/time/time_service.py`
- **time_commands.py** (10 connections) — `server/commands/time_commands.py`
- **CorpseConnectionManagerLike** (9 connections) — `server/services/corpse_lifecycle_service.py`
- **ChronicleState** (9 connections) — `server/time/time_service.py`
- **.get_current_mythos_datetime()** (9 connections) — `server/time/time_service.py`
- **asyncio** (9 connections)
- **.get_daypart()** (8 connections) — `server/time/time_service.py`
- **test_time_event_consumer.py** (8 connections) — `server/tests/unit/time/test_time_event_consumer.py`
- **time/__init__.py** (8 connections) — `server/time/__init__.py`
- **.__init__()** (7 connections) — `server/time/tick_scheduler.py`
- *... and 155 more nodes in this community*

## Relationships

- [ApplicationContainer](ApplicationContainer.md) (30 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (24 shared connections)
- [event_types.py](event_types.py.md) (6 shared connections)
- [EventBus](EventBus.md) (6 shared connections)
- [game_tick_status_effects.py](game_tick_status_effects.py.md) (4 shared connections)
- [ContainerComponent](ContainerComponent.md) (4 shared connections)
- [corpse_lifecycle_service.py](corpse_lifecycle_service.py.md) (3 shared connections)
- [NATSMessageHandler](NATSMessageHandler.md) (3 shared connections)
- [TaskRegistry](TaskRegistry.md) (3 shared connections)
- [RoomService](RoomService.md) (3 shared connections)
- [NPCLifecycleManager](NPCLifecycleManager.md) (3 shared connections)
- [DatabaseError](DatabaseError.md) (3 shared connections)

## Source Files

- `server/app/game_tick_corpses.py`
- `server/commands/time_commands.py`
- `server/container/bundles/time.py`
- `server/events/event_types.py`
- `server/services/corpse_lifecycle_service.py`
- `server/tests/unit/container/test_time_bundle.py`
- `server/tests/unit/time/test_tick_scheduler.py`
- `server/tests/unit/time/test_time_event_consumer.py`
- `server/time/__init__.py`
- `server/time/tick_scheduler.py`
- `server/time/time_event_consumer.py`
- `server/time/time_service.py`

## Audit Trail

- EXTRACTED: 400 (92%)
- INFERRED: 37 (8%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*