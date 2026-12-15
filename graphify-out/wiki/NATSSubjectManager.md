# NATSSubjectManager

> 433 nodes

## Key Concepts

- **NATSSubjectManager** (57 connections) — `server/services/nats_subject_manager/manager.py`
- **test_manager.py** (48 connections) — `server/tests/unit/services/nats_subject_manager/test_manager.py`
- **nats_service.py** (32 connections) — `server/services/nats_service.py`
- **subject_controller.py** (31 connections) — `server/api/admin/subject_controller.py`
- **NATSServicePoolMixin** (28 connections) — `server/services/nats_service_pool.py`
- **test_metrics.py** (27 connections) — `server/tests/unit/services/nats_subject_manager/test_metrics.py`
- **test_subject_controller.py** (24 connections) — `server/tests/unit/api/admin/test_subject_controller.py`
- **SubjectValidator** (23 connections) — `server/services/nats_subject_manager/validation.py`
- **SubjectValidationError** (22 connections) — `server/services/nats_subject_manager/exceptions.py`
- **server/services/nats_subject_manager/__init__.py** (20 connections) — `server/services/nats_subject_manager/__init__.py`
- **manager.py** (20 connections) — `server/services/nats_subject_manager/manager.py`
- **test_pattern_matcher.py** (20 connections) — `server/tests/unit/services/nats_subject_manager/test_pattern_matcher.py`
- **nats_service_pool.py** (19 connections) — `server/services/nats_service_pool.py`
- **PatternNotFoundError** (17 connections) — `server/services/nats_subject_manager/exceptions.py`
- **MissingParameterError** (16 connections) — `server/services/nats_subject_manager/exceptions.py`
- **SubjectManagerMetrics** (16 connections) — `server/services/nats_subject_manager/metrics.py`
- **test_nats_subject_exceptions.py** (16 connections) — `server/tests/unit/services/nats_subject_manager/test_nats_subject_exceptions.py`
- **InvalidPatternError** (15 connections) — `server/services/nats_subject_manager/exceptions.py`
- **test_subscription_patterns.py** (14 connections) — `server/tests/unit/services/nats_subject_manager/test_subscription_patterns.py`
- **PatternMatcher** (13 connections) — `server/services/nats_subject_manager/pattern_matcher.py`
- **nats_subject_manager/exceptions.py** (13 connections) — `server/services/nats_subject_manager/exceptions.py`
- **get_subscription_pattern()** (12 connections) — `server/services/nats_subject_manager/subscription_patterns.py`
- **register_pattern()** (11 connections) — `server/api/admin/subject_controller.py`
- **validate_subject()** (11 connections) — `server/api/admin/subject_controller.py`
- **nats_service_connect.py** (11 connections) — `server/services/nats_service_connect.py`
- *... and 408 more nodes in this community*

## Relationships

- [NATSService](NATSService.md) (26 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (19 shared connections)
- [test_nats_message_handler.py](test_nats_message_handler.py.md) (12 shared connections)
- [LoggedHTTPException](LoggedHTTPException.md) (9 shared connections)
- [DatabaseError](DatabaseError.md) (8 shared connections)
- [test_message_handlers.py](test_message_handlers.py.md) (5 shared connections)
- [test_validation.py](test_validation.py.md) (4 shared connections)
- [test_combat_event_publisher.py](test_combat_event_publisher.py.md) (4 shared connections)
- [NpcDisposition](NpcDisposition.md) (3 shared connections)
- [custom_length_validator](custom_length_validator.md) (3 shared connections)
- [chat_service.py](chat_service.py.md) (2 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (2 shared connections)

## Source Files

- `server/api/admin/subject_controller.py`
- `server/services/nats_metrics.py`
- `server/services/nats_service.py`
- `server/services/nats_service_connect.py`
- `server/services/nats_service_pool.py`
- `server/services/nats_subject_manager/__init__.py`
- `server/services/nats_subject_manager/exceptions.py`
- `server/services/nats_subject_manager/manager.py`
- `server/services/nats_subject_manager/metrics.py`
- `server/services/nats_subject_manager/pattern_matcher.py`
- `server/services/nats_subject_manager/patterns.py`
- `server/services/nats_subject_manager/subscription_patterns.py`
- `server/services/nats_subject_manager/validation.py`
- `server/tests/unit/api/admin/test_subject_controller.py`
- `server/tests/unit/services/nats_subject_manager/test_manager.py`
- `server/tests/unit/services/nats_subject_manager/test_metrics.py`
- `server/tests/unit/services/nats_subject_manager/test_nats_subject_exceptions.py`
- `server/tests/unit/services/nats_subject_manager/test_pattern_matcher.py`
- `server/tests/unit/services/nats_subject_manager/test_subscription_patterns.py`

## Audit Trail

- EXTRACTED: 749 (96%)
- INFERRED: 31 (4%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*