# PlayerCombatService

> 18 nodes

## Key Concepts

- **PlayerCombatService** (47 connections) — `server/services/player_combat_service.py`
- **.clear_player_combat_state()** (5 connections) — `server/services/player_combat_service.py`
- **.handle_combat_end()** (4 connections) — `server/services/player_combat_service.py`
- **test_handle_combat_start()** (4 connections) — `server/tests/unit/services/test_player_combat_service.py`
- **.cleanup_stale_combat_states()** (3 connections) — `server/services/player_combat_service.py`
- **.get_combat_stats()** (2 connections) — `server/services/player_combat_service.py`
- **.__init__()** (2 connections) — `server/services/player_combat_service.py`
- **.set_level_service()** (2 connections) — `server/services/player_combat_service.py`
- **.set_npc_combat_integration_service()** (2 connections) — `server/services/player_combat_service.py`
- **Attach NPC combat integration for UUID/XP mapping (post-construction wiring).** (1 connections) — `server/services/player_combat_service.py`
- **Attach the LevelService (post-construction wiring, matching…** (1 connections) — `server/services/player_combat_service.py`
- **Clear a player's combat state. Args: player_id: ID of the player** (1 connections) — `server/services/player_combat_service.py`
- **Handle combat end by clearing all players in the combat. Args: combat_id: ID of…** (1 connections) — `server/services/player_combat_service.py`
- **Clean up stale combat states. Returns: Number of stale states cleaned up** (1 connections) — `server/services/player_combat_service.py`
- **Get statistics about player combat states. Returns: Dictionary with combat…** (1 connections) — `server/services/player_combat_service.py`
- **Service for managing player combat state and XP rewards. This service tracks…** (1 connections) — `server/services/player_combat_service.py`
- **Initialize the player combat service. Args: persistence: Persistence layer for…** (1 connections) — `server/services/player_combat_service.py`
- **Test handle_combat_start tracks combat state.** (1 connections) — `server/tests/unit/services/test_player_combat_service.py`

## Relationships

- [test_player_combat_service.py](test_player_combat_service.py.md) (21 shared connections)
- [UUID](UUID.md) (12 shared connections)
- [PlayerCombatState](PlayerCombatState.md) (5 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (3 shared connections)
- [fixture](fixture.md) (1 shared connections)

## Source Files

- `server/services/player_combat_service.py`
- `server/tests/unit/services/test_player_combat_service.py`

## Audit Trail

- EXTRACTED: 35 (57%)
- INFERRED: 26 (43%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*