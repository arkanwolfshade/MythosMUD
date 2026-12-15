# test_passive_corruption_flux_rate_overrides.py

> 50 nodes

## Key Concepts

- **test_passive_corruption_flux_rate_overrides.py** (34 connections) — `server/tests/unit/services/test_passive_corruption_flux_rate_overrides.py`
- **CorruptionOverride** (24 connections) — `server/services/passive_corruption_flux/config.py`
- **passive_corruption_flux/rate_overrides.py** (20 connections) — `server/services/passive_corruption_flux/rate_overrides.py`
- **passive_corruption_flux/config.py** (14 connections) — `server/services/passive_corruption_flux/config.py`
- **_process_override_row()** (13 connections) — `server/services/passive_corruption_flux/rate_overrides.py`
- **_async_load_corruption_overrides()** (10 connections) — `server/services/passive_corruption_flux/rate_overrides.py`
- **_extract_corruption_override()** (10 connections) — `server/services/passive_corruption_flux/rate_overrides.py`
- **_mock_row()** (8 connections) — `server/tests/unit/services/test_passive_corruption_flux_rate_overrides.py`
- **_CorruptionOverrideLoadResult** (7 connections) — `server/services/passive_corruption_flux/rate_overrides.py`
- **_parse_special_rules_from_raw()** (7 connections) — `server/services/passive_corruption_flux/rate_overrides.py`
- **_empty_result()** (7 connections) — `server/tests/unit/services/test_passive_corruption_flux_rate_overrides.py`
- **test_async_load_corruption_overrides_success()** (7 connections) — `server/tests/unit/services/test_passive_corruption_flux_rate_overrides.py`
- **load_corruption_overrides()** (6 connections) — `server/services/passive_corruption_flux/rate_overrides.py`
- **_normalize_database_url()** (6 connections) — `server/services/passive_corruption_flux/rate_overrides.py`
- **_parse_zone_stable_id()** (6 connections) — `server/services/passive_corruption_flux/rate_overrides.py`
- **test_async_load_corruption_overrides_missing_database_url()** (5 connections) — `server/tests/unit/services/test_passive_corruption_flux_rate_overrides.py`
- **test_process_override_row_subzone_level()** (5 connections) — `server/tests/unit/services/test_passive_corruption_flux_rate_overrides.py`
- **test_process_override_row_zone_level()** (5 connections) — `server/tests/unit/services/test_passive_corruption_flux_rate_overrides.py`
- **test_load_corruption_overrides_success()** (4 connections) — `server/tests/unit/services/test_passive_corruption_flux_rate_overrides.py`
- **test_process_override_row_missing_keys_is_skipped()** (4 connections) — `server/tests/unit/services/test_passive_corruption_flux_rate_overrides.py`
- **test_extract_corruption_override_both()** (3 connections) — `server/tests/unit/services/test_passive_corruption_flux_rate_overrides.py`
- **test_extract_corruption_override_rate_only()** (3 connections) — `server/tests/unit/services/test_passive_corruption_flux_rate_overrides.py`
- **test_extract_corruption_override_target_only()** (3 connections) — `server/tests/unit/services/test_passive_corruption_flux_rate_overrides.py`
- **test_load_corruption_overrides_returns_empty_on_error()** (3 connections) — `server/tests/unit/services/test_passive_corruption_flux_rate_overrides.py`
- **MonkeyPatch** (3 connections)
- *... and 25 more nodes in this community*

## Relationships

- [test_passive_corruption_flux_service.py](test_passive_corruption_flux_service.py.md) (8 shared connections)
- [PassiveCorruptionFluxService](PassiveCorruptionFluxService.md) (8 shared connections)
- [test_rate_overrides.py](test_rate_overrides.py.md) (6 shared connections)
- [test_passive_lucidity_flux_service.py](test_passive_lucidity_flux_service.py.md) (3 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (3 shared connections)
- [ValueError](ValueError.md) (1 shared connections)
- [PlayerSnapshot](PlayerSnapshot.md) (1 shared connections)
- [player_snapshot.py](player_snapshot.py.md) (1 shared connections)
- [log_and_raise](log_and_raise.md) (1 shared connections)

## Source Files

- `server/services/passive_corruption_flux/config.py`
- `server/services/passive_corruption_flux/rate_overrides.py`
- `server/tests/unit/services/test_passive_corruption_flux_rate_overrides.py`

## Audit Trail

- EXTRACTED: 136 (96%)
- INFERRED: 6 (4%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*