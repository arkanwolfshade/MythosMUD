# QuestService

> 118 nodes

## Key Concepts

- **QuestService** (96 connections) — `server/game/quest/quest_service.py`
- **test_quest_service.py** (73 connections) — `server/tests/unit/game/test_quest_service.py`
- **_Quests** (52 connections) — `server/tests/unit/game/test_quest_service.py`
- **_MockDefRepo** (46 connections) — `server/tests/unit/game/test_quest_service.py`
- **asyncio** (43 connections)
- **_make_definition_row()** (27 connections) — `server/tests/unit/game/test_quest_service.py`
- **_message()** (17 connections) — `server/tests/unit/game/test_quest_service.py`
- **quest_service()** (13 connections) — `server/tests/unit/game/test_quest_service.py`
- **test_turn_in_inventory_full_blocks_item_reward()** (9 connections) — `server/tests/unit/game/test_quest_service.py`
- **_make_turn_in_definition_row()** (8 connections) — `server/tests/unit/game/test_quest_service.py`
- **test_abandon_no_instance()** (8 connections) — `server/tests/unit/game/test_quest_service.py`
- **test_abandon_not_active()** (8 connections) — `server/tests/unit/game/test_quest_service.py`
- **test_abandon_success()** (8 connections) — `server/tests/unit/game/test_quest_service.py`
- **test_start_quest_already_active()** (8 connections) — `server/tests/unit/game/test_quest_service.py`
- **test_start_quest_already_completed()** (8 connections) — `server/tests/unit/game/test_quest_service.py`
- **test_start_quest_prereq_not_met()** (8 connections) — `server/tests/unit/game/test_quest_service.py`
- **test_start_quest_reaccept_after_abandon()** (8 connections) — `server/tests/unit/game/test_quest_service.py`
- **test_start_quest_success()** (8 connections) — `server/tests/unit/game/test_quest_service.py`
- **test_turn_in_auto_complete_returns_error()** (8 connections) — `server/tests/unit/game/test_quest_service.py`
- **test_turn_in_no_active_instance_returns_error()** (8 connections) — `server/tests/unit/game/test_quest_service.py`
- **test_turn_in_wrong_entity_returns_error()** (8 connections) — `server/tests/unit/game/test_quest_service.py`
- **_DefinitionRow** (7 connections) — `server/tests/unit/game/test_quest_service.py`
- **_complete_tutorial_with_rewards()** (7 connections) — `server/tests/unit/game/test_quest_service.py`
- **_make_kill_definition_row()** (7 connections) — `server/tests/unit/game/test_quest_service.py`
- **test_a_failed_commit_publishes_nothing_and_leaves_the_quest_unchanged()** (7 connections) — `server/tests/unit/game/test_quest_service.py`
- *... and 93 more nodes in this community*

## Relationships

- [quest_service.py](quest_service.py.md) (30 shared connections)
- [PlayerQuestsPart](PlayerQuestsPart.md) (7 shared connections)
- [PlayerAggregate](PlayerAggregate.md) (6 shared connections)
- [LoggedHTTPException](LoggedHTTPException.md) (4 shared connections)
- [test_lifespan_event_subscriptions.py](test_lifespan_event_subscriptions.py.md) (4 shared connections)
- [test_quest_service_collect.py](test_quest_service_collect.py.md) (3 shared connections)
- [.container](container.md) (3 shared connections)
- [server/dependencies.py](server-dependencies.py.md) (3 shared connections)
- [FakeDatabase](FakeDatabase.md) (3 shared connections)
- [PlayerRegistry](PlayerRegistry.md) (2 shared connections)
- [event_types.py](event_types.py.md) (2 shared connections)
- [test_quest_flow.py](test_quest_flow.py.md) (1 shared connections)

## Source Files

- `server/game/quest/quest_service.py`
- `server/tests/unit/game/test_quest_service.py`

## Audit Trail

- EXTRACTED: 375 (87%)
- INFERRED: 55 (13%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*