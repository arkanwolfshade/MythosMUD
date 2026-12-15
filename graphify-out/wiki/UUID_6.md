# UUID

> 34 nodes

## Key Concepts

- **UUID** (13 connections)
- **.adjust_corruption()** (6 connections) — `server/async_persistence.py`
- **.add_player_effect()** (5 connections) — `server/async_persistence.py`
- **._adjust_lucidity()** (4 connections) — `server/async_persistence.py`
- **._adjust_stat()** (4 connections) — `server/async_persistence.py`
- **.apply_fear()** (4 connections) — `server/async_persistence.py`
- **.apply_lucidity_gain()** (4 connections) — `server/async_persistence.py`
- **.apply_lucidity_loss()** (4 connections) — `server/async_persistence.py`
- **._effects()** (4 connections) — `server/async_persistence.py`
- **.gain_occult_knowledge()** (4 connections) — `server/async_persistence.py`
- **.get_player_by_id()** (4 connections) — `server/async_persistence.py`
- **.get_players_batch()** (4 connections) — `server/async_persistence.py`
- **.remove_player_effects_by_type()** (4 connections) — `server/async_persistence.py`
- **.update_player_last_active()** (4 connections) — `server/async_persistence.py`
- **.delete_player()** (3 connections) — `server/async_persistence.py`
- **.get_current_lcd()** (3 connections) — `server/async_persistence.py`
- **.get_player_ids_with_effects()** (3 connections) — `server/async_persistence.py`
- **.soft_delete_player()** (3 connections) — `server/async_persistence.py`
- **datetime** (2 connections)
- **Unpack** (1 connections)
- **Get a player by ID: the player registry's copy once wired, else…** (1 connections) — `server/async_persistence.py`
- **Soft delete a player (sets is_deleted=True). Delegates to PlayerRepository.** (1 connections) — `server/async_persistence.py`
- **Get multiple players by IDs in a single batch query. This method uses a single…** (1 connections) — `server/async_persistence.py`
- **Delete a player. Delegates to PlayerRepository.** (1 connections) — `server/async_persistence.py`
- **Record a player's activity (now, unless given) as a player registry unit; the…** (1 connections) — `server/async_persistence.py`
- *... and 9 more nodes in this community*

## Relationships

- [AsyncPersistenceLayer](AsyncPersistenceLayer.md) (17 shared connections)
- [PlayerSnapshot](PlayerSnapshot.md) (6 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (2 shared connections)
- [is_player_in_login_grace_period](is_player_in_login_grace_period.md) (1 shared connections)
- [AsyncPersistenceContainerFacade](AsyncPersistenceContainerFacade.md) (1 shared connections)
- [test_passive_corruption_flux_service.py](test_passive_corruption_flux_service.py.md) (1 shared connections)
- [PlayerEffectsWriting](PlayerEffectsWriting.md) (1 shared connections)

## Source Files

- `server/async_persistence.py`

## Audit Trail

- EXTRACTED: 63 (100%)
- INFERRED: 0 (0%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*