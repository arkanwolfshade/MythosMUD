# FollowService

> 207 nodes

## Key Concepts

- **FollowService** (78 connections) — `server/game/follow_service.py`
- **test_follow_service.py** (55 connections) — `server/tests/unit/game/test_follow_service.py`
- **follow_service.py** (31 connections) — `server/game/follow_service.py`
- **follow_movement.py** (29 connections) — `server/game/follow_movement.py`
- **asyncio** (22 connections)
- **_FollowMovementHost** (20 connections) — `server/game/follow_movement.py`
- **FollowActionResult** (15 connections) — `server/game/follow_types.py`
- **str_id()** (15 connections) — `server/game/follow_types.py`
- **test_follow_movement.py** (14 connections) — `server/tests/unit/game/test_follow_movement.py`
- **FollowPersistence** (12 connections) — `server/game/follow_types.py`
- **follow_types.py** (12 connections) — `server/game/follow_types.py`
- **FollowStatePayload** (11 connections) — `server/game/follow_types.py`
- **propagate_follower_move()** (11 connections) — `server/game/follow_movement.py`
- **.request_follow()** (10 connections) — `server/game/follow_service.py`
- **_host()** (9 connections) — `server/tests/unit/game/test_follow_movement.py`
- **UUID** (9 connections)
- **FollowPlayerView** (8 connections) — `server/game/follow_types.py`
- **.get_following_display()** (8 connections) — `server/game/follow_service.py`
- **.__init__()** (8 connections) — `server/game/follow_service.py`
- **._send_result_to_player()** (8 connections) — `server/game/follow_service.py`
- **is_npc_follow_value()** (8 connections) — `server/game/follow_types.py`
- **asyncio** (8 connections)
- **PendingFollowRequest** (7 connections) — `server/game/follow_types.py`
- **ensure_follower_standing()** (7 connections) — `server/game/follow_movement.py`
- **stand_follower_for_move()** (7 connections) — `server/game/follow_movement.py`
- *... and 182 more nodes in this community*

## Relationships

- [event_types.py](event_types.py.md) (23 shared connections)
- [MovementService](MovementService.md) (12 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (8 shared connections)
- [ConnectionManager](ConnectionManager.md) (4 shared connections)
- [test_follow_flow.py](test_follow_flow.py.md) (3 shared connections)
- [EventBus](EventBus.md) (3 shared connections)
- [posture_notify.py](posture_notify.py.md) (3 shared connections)
- [test_utility_threat.py](test_utility_threat.py.md) (3 shared connections)
- [resolve_lazy_attr](resolve_lazy_attr.md) (3 shared connections)
- [test_party_service.py](test_party_service.py.md) (3 shared connections)
- [UserManager](UserManager.md) (2 shared connections)
- [AttributeError](AttributeError.md) (2 shared connections)

## Source Files

- `server/game/follow_movement.py`
- `server/game/follow_service.py`
- `server/game/follow_types.py`
- `server/tests/unit/game/test_follow_movement.py`
- `server/tests/unit/game/test_follow_service.py`

## Audit Trail

- EXTRACTED: 401 (86%)
- INFERRED: 66 (14%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*