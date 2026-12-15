# player_snapshot.py

> 166 nodes

## Key Concepts

- **player_snapshot.py** (125 connections) — `server/models/player_snapshot.py`
- **player_respawn_service.py** (57 connections) — `server/services/player_respawn_service.py`
- **server/models/game.py** (46 connections) — `server/models/game.py`
- **PlayerHealthService** (41 connections) — `server/services/player_health_service.py`
- **DpChange** (32 connections) — `server/models/player_dp.py`
- **PlayerNotFoundError** (31 connections) — `server/game/player_registry/registry.py`
- **player_death_service.py** (29 connections) — `server/services/player_death_service.py`
- **player_dp.py** (28 connections) — `server/models/player_dp.py`
- **player_health_service.py** (28 connections) — `server/services/player_health_service.py`
- **spawn_defaults.py** (25 connections) — `server/constants/spawn_defaults.py`
- **combat_attack_handler.py** (25 connections) — `server/services/combat_attack_handler.py`
- **PositionState** (24 connections) — `server/models/game.py`
- **test_combat_registry_wiring.py** (23 connections) — `server/tests/unit/container/test_combat_registry_wiring.py`
- **player_respawn_state.py** (22 connections) — `server/services/player_respawn_state.py`
- **player_respawn_wrapper.py** (20 connections) — `server/game/player_respawn_wrapper.py`
- **player_schema_converter.py** (20 connections) — `server/game/player_schema_converter.py`
- **test_player_health_service.py** (19 connections) — `server/tests/unit/services/test_player_health_service.py`
- **restored()** (17 connections) — `server/models/player_dp.py`
- **RecordingPersistence** (16 connections) — `server/tests/unit/container/test_combat_registry_wiring.py`
- **dp_of()** (16 connections) — `server/models/player_dp.py`
- **test_player_dp.py** (16 connections) — `server/tests/unit/models/test_player_dp.py`
- **decayed()** (14 connections) — `server/models/player_dp.py`
- **set_to()** (14 connections) — `server/models/player_dp.py`
- **.apply_in()** (13 connections) — `server/services/player_health_service.py`
- **damaged()** (12 connections) — `server/models/player_dp.py`
- *... and 141 more nodes in this community*

## Relationships

- [PlayerRespawnService](PlayerRespawnService.md) (24 shared connections)
- [PlayerSnapshot](PlayerSnapshot.md) (23 shared connections)
- [game_tick_status_effects.py](game_tick_status_effects.py.md) (22 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (17 shared connections)
- [PlayerAggregate](PlayerAggregate.md) (16 shared connections)
- [player_service.py](player_service.py.md) (12 shared connections)
- [CombatParticipant](CombatParticipant.md) (12 shared connections)
- [test_first_exposure.py](test_first_exposure.py.md) (12 shared connections)
- [DatabaseError](DatabaseError.md) (11 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (11 shared connections)
- [test_player_death_service.py](test_player_death_service.py.md) (11 shared connections)
- [test_player_schema_converter_weapon.py](test_player_schema_converter_weapon.py.md) (10 shared connections)

## Source Files

- `server/constants/spawn_defaults.py`
- `server/game/player_registry/registry.py`
- `server/game/player_respawn_wrapper.py`
- `server/game/player_schema_converter.py`
- `server/models/corruption.py`
- `server/models/game.py`
- `server/models/player_dp.py`
- `server/models/player_snapshot.py`
- `server/schemas/game/weapon.py`
- `server/services/combat_attack_handler.py`
- `server/services/combat_service_types.py`
- `server/services/player_death_service.py`
- `server/services/player_health_service.py`
- `server/services/player_respawn_service.py`
- `server/services/player_respawn_state.py`
- `server/tests/unit/container/test_combat_registry_wiring.py`
- `server/tests/unit/game/test_player_schema_converter.py`
- `server/tests/unit/models/test_player_dp.py`
- `server/tests/unit/services/test_player_health_service.py`

## Audit Trail

- EXTRACTED: 744 (96%)
- INFERRED: 35 (4%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*