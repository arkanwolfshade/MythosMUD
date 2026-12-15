# _DpCandidateReader

> 10 nodes

## Key Concepts

- **_DpCandidateReader** (5 connections) — `server/services/player_death_service.py`
- **_DecayEventPublisher** (4 connections) — `server/services/player_death_service.py`
- **.publish()** (3 connections) — `server/services/player_death_service.py`
- **.get_players_not_clearly_alive()** (3 connections) — `server/services/player_death_service.py`
- **PlayerDPDecayEvent** (2 connections)
- **Protocol** (2 connections)
- **The event bus, as the decay publishes to it.** (1 connections) — `server/services/player_death_service.py`
- **Deliver a DP decay event.** (1 connections) — `server/services/player_death_service.py`
- **The per-tick prefilter, as persistence answers it (AsyncPersistenceLayer).** (1 connections) — `server/services/player_death_service.py`
- **Players whose stats.current_dp is NOT a JSON number > 0 (normally none): a…** (1 connections) — `server/services/player_death_service.py`

## Relationships

- [player_snapshot.py](player_snapshot.py.md) (3 shared connections)
- [PlayerSnapshot](PlayerSnapshot.md) (2 shared connections)

## Source Files

- `server/services/player_death_service.py`

## Audit Trail

- EXTRACTED: 13 (93%)
- INFERRED: 1 (7%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*