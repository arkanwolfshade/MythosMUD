# deque

> 19 nodes

## Key Concepts

- **deque** (27 connections)
- **.add_message()** (4 connections) — `server/realtime/message_queue.py`
- **.cleanup_old_messages()** (4 connections) — `server/realtime/message_queue.py`
- **._is_message_recent()** (4 connections) — `server/realtime/message_queue.py`
- **Any** (4 connections)
- **.cleanup_large_structures()** (3 connections) — `server/realtime/message_queue.py`
- **.get_messages()** (3 connections) — `server/realtime/message_queue.py`
- **.get_stats()** (3 connections) — `server/realtime/message_queue.py`
- **._nearest_free_cell()** (3 connections) — `server/services/coordinate_generator.py`
- **.__init__()** (3 connections) — `server/services/nats_subject_manager/metrics.py`
- **.__init__()** (2 connections) — `server/services/nats_metrics.py`
- **Clean up old messages to prevent memory bloat. Args: max_age_seconds: Maximum…** (1 connections) — `server/realtime/message_queue.py`
- **Clean up large data structures to prevent memory bloat. Args: max_entries:…** (1 connections) — `server/realtime/message_queue.py`
- **Check if a message is recent (within the specified age limit). Args: msg:…** (1 connections) — `server/realtime/message_queue.py`
- **Get message queue statistics. Returns: Dict[str, Any]: Statistics about the…** (1 connections) — `server/realtime/message_queue.py`
- **Add a message to a player's pending message queue. Args: player_id: The…** (1 connections) — `server/realtime/message_queue.py`
- **Get all pending messages for a player and clear the queue. Args: player_id: The…** (1 connections) — `server/realtime/message_queue.py`
- **Find the nearest unoccupied cell to (x, y), preferring (x, y) itself. #…** (1 connections) — `server/services/coordinate_generator.py`
- **Initialize metrics collection.** (1 connections) — `server/services/nats_subject_manager/metrics.py`

## Relationships

- [MessageQueue](MessageQueue.md) (13 shared connections)
- [deque](deque.md) (5 shared connections)
- [CoordinateGenerator](CoordinateGenerator.md) (2 shared connections)
- [PersonalMessageSender](PersonalMessageSender.md) (2 shared connections)
- [NATSService](NATSService.md) (1 shared connections)
- [NATSSubjectManager](NATSSubjectManager.md) (1 shared connections)
- [author_sanitarium_coords.py](author_sanitarium_coords.py.md) (1 shared connections)
- [ErrorMonitor](ErrorMonitor.md) (1 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (1 shared connections)
- [PerformanceMonitor](PerformanceMonitor.md) (1 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (1 shared connections)
- [CombatConfigurationService](CombatConfigurationService.md) (1 shared connections)

## Source Files

- `server/realtime/message_queue.py`
- `server/services/coordinate_generator.py`
- `server/services/nats_metrics.py`
- `server/services/nats_subject_manager/metrics.py`

## Audit Trail

- EXTRACTED: 27 (55%)
- INFERRED: 22 (45%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*