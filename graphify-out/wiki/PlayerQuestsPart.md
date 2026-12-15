# PlayerQuestsPart

> 84 nodes

## Key Concepts

- **PlayerQuestsPart** (47 connections) — `server/game/player_registry/player_quests.py`
- **QuestInstanceData** (35 connections) — `server/game/player_registry/player_quests.py`
- **test_player_quests.py** (26 connections) — `server/tests/unit/game/player_registry/test_player_quests.py`
- **.session()** (25 connections) — `server/tests/fixtures/shared/player_registry.py`
- **_instance()** (14 connections) — `server/tests/unit/game/player_registry/test_player_quests.py`
- **PlayerQuestsView** (10 connections) — `server/game/player_registry/aggregate.py`
- **_QuestRowsSession** (10 connections) — `server/tests/unit/game/player_registry/test_player_quests.py`
- **._start_quest_validation_error()** (8 connections) — `server/game/quest/quest_service.py`
- **._check_prerequisites()** (7 connections) — `server/game/quest/quest_service.py`
- **.from_rows()** (6 connections) — `server/game/player_registry/player_quests.py`
- **test_the_delete_is_written_once()** (6 connections) — `server/tests/unit/game/player_registry/test_player_quests.py`
- **.set()** (5 connections) — `server/game/player_registry/player_quests.py`
- **test_a_cleared_part_deletes_the_players_rows_then_upserts_what_was_set_afterwards()** (5 connections) — `server/tests/unit/game/player_registry/test_player_quests.py`
- **test_captured_write_upserts_every_instance_and_clears_the_flags()** (5 connections) — `server/tests/unit/game/player_registry/test_player_quests.py`
- **test_removing_one_quest_deletes_the_rows_and_writes_the_others_back()** (5 connections) — `server/tests/unit/game/player_registry/test_player_quests.py`
- **.from_row()** (4 connections) — `server/game/player_registry/player_quests.py`
- **._all_required_completed()** (4 connections) — `server/game/quest/quest_service.py`
- **._any_required_completed()** (4 connections) — `server/game/quest/quest_service.py`
- **test_the_default_loader_reads_the_players_quests_with_the_row()** (4 connections) — `server/tests/unit/game/player_registry/test_player_quests.py`
- **.active()** (3 connections) — `server/game/player_registry/aggregate.py`
- **.all()** (3 connections) — `server/game/player_registry/aggregate.py`
- **.completed()** (3 connections) — `server/game/player_registry/aggregate.py`
- **.get()** (3 connections) — `server/game/player_registry/aggregate.py`
- **.active()** (3 connections) — `server/game/player_registry/player_quests.py`
- **.all()** (3 connections) — `server/game/player_registry/player_quests.py`
- *... and 59 more nodes in this community*

## Relationships

- [PlayerAggregate](PlayerAggregate.md) (35 shared connections)
- [quest_service.py](quest_service.py.md) (10 shared connections)
- [QuestService](QuestService.md) (7 shared connections)
- [FakeDatabase](FakeDatabase.md) (7 shared connections)
- [PlayerRegistry](PlayerRegistry.md) (6 shared connections)
- [PlayerRowPart](PlayerRowPart.md) (4 shared connections)
- [test_quest_service_collect.py](test_quest_service_collect.py.md) (3 shared connections)
- [services/test_e2e_player_support.py](services-test_e2e_player_support.py.md) (1 shared connections)
- [_FakeSession](_FakeSession.md) (1 shared connections)
- [PlayerRepository](PlayerRepository.md) (1 shared connections)
- [test_corruption_round_trip.py](test_corruption_round_trip.py.md) (1 shared connections)
- [PlayerSavePreparer](PlayerSavePreparer.md) (1 shared connections)

## Source Files

- `server/game/player_registry/aggregate.py`
- `server/game/player_registry/player_quests.py`
- `server/game/quest/quest_service.py`
- `server/tests/fixtures/shared/player_registry.py`
- `server/tests/unit/game/player_registry/test_player_lucidity.py`
- `server/tests/unit/game/player_registry/test_player_quests.py`
- `server/tests/unit/game/test_quest_service.py`

## Audit Trail

- EXTRACTED: 184 (85%)
- INFERRED: 33 (15%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*