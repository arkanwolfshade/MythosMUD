# test_passive_lucidity_flux_service.py

> 120 nodes

## Key Concepts

- **test_passive_lucidity_flux_service.py** (45 connections) — `server/tests/unit/services/test_passive_lucidity_flux_service.py`
- **passive_lucidity_flux/service.py** (37 connections) — `server/services/passive_lucidity_flux/service.py`
- **LucidityFluxService** (30 connections) — `server/services/passive_lucidity_flux/service.py`
- **_make_service()** (28 connections) — `server/tests/unit/services/test_passive_lucidity_flux_service.py`
- **.process_tick()** (15 connections) — `server/services/passive_lucidity_flux/service.py`
- **._resolve_context_async()** (12 connections) — `server/services/passive_lucidity_flux/service.py`
- **passive_lucidity_flux/config.py** (12 connections) — `server/services/passive_lucidity_flux/config.py`
- **._process_single_player()** (11 connections) — `server/services/passive_lucidity_flux/service.py`
- **._resolve_context()** (10 connections) — `server/services/passive_lucidity_flux/service.py`
- **asyncio** (10 connections)
- **FluxServiceConfig** (9 connections) — `server/services/passive_lucidity_flux/config.py`
- **FluxRoom** (9 connections) — `server/services/passive_lucidity_flux/service.py`
- **PlayerFluxCtx** (9 connections) — `server/services/passive_lucidity_flux/service.py`
- **._lookup_base_flux_for_room()** (9 connections) — `server/services/passive_lucidity_flux/service.py`
- **period_label()** (8 connections) — `server/services/passive_lucidity_flux/config.py`
- **._apply_player_flux_adjustment()** (8 connections) — `server/services/passive_lucidity_flux/service.py`
- **._filter_active_players()** (8 connections) — `server/services/passive_lucidity_flux/service.py`
- **test_process_single_player_skips_missing_player_fk()** (8 connections) — `server/tests/unit/services/test_passive_lucidity_flux_service.py`
- **test_process_tick_applies_adjustment()** (8 connections) — `server/tests/unit/services/test_passive_lucidity_flux_service.py`
- **PassiveLucidityFluxService** (8 connections)
- **passive_lucidity_flux/models.py** (8 connections) — `server/services/passive_lucidity_flux/models.py`
- **datetime** (8 connections)
- **.__init__()** (7 connections) — `server/services/passive_lucidity_flux/service.py`
- **normalize_environment_config()** (6 connections) — `server/services/passive_lucidity_flux/config.py`
- **._build_room_cache()** (6 connections) — `server/services/passive_lucidity_flux/service.py`
- *... and 95 more nodes in this community*

## Relationships

- [LucidityService](LucidityService.md) (13 shared connections)
- [PlayerSnapshot](PlayerSnapshot.md) (13 shared connections)
- [PlayerAggregate](PlayerAggregate.md) (11 shared connections)
- [PassiveCorruptionFluxService](PassiveCorruptionFluxService.md) (6 shared connections)
- [lucidity_registry](lucidity_registry.md) (6 shared connections)
- [AsyncPersistenceLayer](AsyncPersistenceLayer.md) (5 shared connections)
- [PlayerRegistry](PlayerRegistry.md) (5 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (4 shared connections)
- [test_passive_corruption_flux_rate_overrides.py](test_passive_corruption_flux_rate_overrides.py.md) (3 shared connections)
- [hallucinations.py](hallucinations.py.md) (3 shared connections)
- [player_snapshot.py](player_snapshot.py.md) (2 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (2 shared connections)

## Source Files

- `server/services/passive_lucidity_flux/__init__.py`
- `server/services/passive_lucidity_flux/config.py`
- `server/services/passive_lucidity_flux/models.py`
- `server/services/passive_lucidity_flux/service.py`
- `server/services/passive_lucidity_flux_service.py`
- `server/tests/unit/services/test_passive_lucidity_flux_service.py`

## Audit Trail

- EXTRACTED: 310 (98%)
- INFERRED: 7 (2%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*