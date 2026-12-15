# PlayerMpService

> 54 nodes

## Key Concepts

- **PlayerMpService** (30 connections) — `server/services/player_mp_service.py`
- **player_mp_service.py** (20 connections) — `server/services/player_mp_service.py`
- **player_creation_service.py** (19 connections) — `server/game/player_creation_service.py`
- **MpChange** (18 connections) — `server/models/player_mp.py`
- **test_player_mp_service.py** (15 connections) — `server/tests/unit/services/test_player_mp_service.py`
- **player_mp.py** (13 connections) — `server/models/player_mp.py`
- **test_player_mp.py** (13 connections) — `server/tests/unit/models/test_player_mp.py`
- **after_gaining()** (11 connections) — `server/models/player_mp.py`
- **max_mp_of()** (11 connections) — `server/models/player_mp.py`
- **mp_of()** (11 connections) — `server/models/player_mp.py`
- **after_spending()** (10 connections) — `server/models/player_mp.py`
- **set_to()** (9 connections) — `server/models/player_mp.py`
- **announce_mp()** (8 connections) — `server/services/player_mp_service.py`
- **.drain()** (7 connections) — `server/services/player_mp_service.py`
- **._run()** (7 connections) — `server/services/player_mp_service.py`
- **_harness()** (7 connections) — `server/tests/unit/services/test_player_mp_service.py`
- **UUID** (7 connections)
- **.restore()** (6 connections) — `server/services/player_mp_service.py`
- **.set_mp()** (6 connections) — `server/services/player_mp_service.py`
- **.spend()** (6 connections) — `server/services/player_mp_service.py`
- **asyncio** (6 connections)
- **_write()** (5 connections) — `server/services/player_mp_service.py`
- **test_spend_commits_only_the_new_mp()** (5 connections) — `server/tests/unit/services/test_player_mp_service.py`
- **test_an_unknown_player_raises()** (4 connections) — `server/tests/unit/services/test_player_mp_service.py`
- **test_drain_moves_what_the_target_loses_in_one_commit()** (4 connections) — `server/tests/unit/services/test_player_mp_service.py`
- *... and 29 more nodes in this community*

## Relationships

- [lucidity_registry](lucidity_registry.md) (13 shared connections)
- [player_service.py](player_service.py.md) (12 shared connections)
- [lifespan_magic.py](lifespan_magic.py.md) (6 shared connections)
- [create_test_player](create_test_player.md) (5 shared connections)
- [PlayerCreationService](PlayerCreationService.md) (4 shared connections)
- [PlayerAggregate](PlayerAggregate.md) (4 shared connections)
- [admin_setstat_command.py](admin_setstat_command.py.md) (3 shared connections)
- [LucidityHarness](LucidityHarness.md) (3 shared connections)
- [PlayerRegistry](PlayerRegistry.md) (2 shared connections)
- [DatabaseError](DatabaseError.md) (2 shared connections)
- [player_snapshot.py](player_snapshot.py.md) (2 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (2 shared connections)

## Source Files

- `server/game/player_creation_service.py`
- `server/models/player_mp.py`
- `server/services/player_mp_service.py`
- `server/tests/unit/models/test_player_mp.py`
- `server/tests/unit/services/test_player_mp_service.py`

## Audit Trail

- EXTRACTED: 171 (91%)
- INFERRED: 16 (9%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*