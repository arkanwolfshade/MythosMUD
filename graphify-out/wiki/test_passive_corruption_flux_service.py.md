# test_passive_corruption_flux_service.py

> 32 nodes

## Key Concepts

- **test_passive_corruption_flux_service.py** (36 connections) — `server/tests/unit/services/test_passive_corruption_flux_service.py`
- **CorruptionUpdateResult** (22 connections) — `server/models/corruption.py`
- **_make_service()** (22 connections) — `server/tests/unit/services/test_passive_corruption_flux_service.py`
- **_room()** (14 connections) — `server/tests/unit/services/test_passive_corruption_flux_service.py`
- **test_innsmouth_pier_converges_upward_and_clamps_at_its_own_ceiling()** (9 connections) — `server/tests/unit/services/test_passive_corruption_flux_service.py`
- **test_process_tick_for_player_applies_bounded_rising_delta()** (8 connections) — `server/tests/unit/services/test_passive_corruption_flux_service.py`
- **test_lookup_db_override_wins_over_static_config()** (5 connections) — `server/tests/unit/services/test_passive_corruption_flux_service.py`
- **test_process_tick_for_player_zero_delta_skips_write()** (5 connections) — `server/tests/unit/services/test_passive_corruption_flux_service.py`
- **test_room_attribute_rate_wins_over_db_override()** (5 connections) — `server/tests/unit/services/test_passive_corruption_flux_service.py`
- **test_room_attribute_target_wins_over_db_override()** (5 connections) — `server/tests/unit/services/test_passive_corruption_flux_service.py`
- **asyncio** (5 connections)
- **_player()** (4 connections) — `server/tests/unit/services/test_passive_corruption_flux_service.py`
- **test_room_authoring_only_rate_still_inherits_db_target()** (4 connections) — `server/tests/unit/services/test_passive_corruption_flux_service.py`
- **.adjust_corruption()** (3 connections) — `server/services/corruption_service.py`
- **test_lookup_rate_and_target_environment_defaults()** (3 connections) — `server/tests/unit/services/test_passive_corruption_flux_service.py`
- **test_lookup_rate_night_profile_differs_from_day()** (3 connections) — `server/tests/unit/services/test_passive_corruption_flux_service.py`
- **test_lookup_target_room_attribute_takes_precedence()** (3 connections) — `server/tests/unit/services/test_passive_corruption_flux_service.py`
- **test_process_tick_for_player_no_persistence_is_noop()** (3 connections) — `server/tests/unit/services/test_passive_corruption_flux_service.py`
- **test_process_tick_for_player_skipped_off_cadence()** (3 connections) — `server/tests/unit/services/test_passive_corruption_flux_service.py`
- **test_room_attribute_rate_wins_over_environment_default()** (3 connections) — `server/tests/unit/services/test_passive_corruption_flux_service.py`
- **test_apply_residual_accumulates_then_emits_delta()** (2 connections) — `server/tests/unit/services/test_passive_corruption_flux_service.py`
- **test_bound_delta_caps_rise_at_room_target()** (2 connections) — `server/tests/unit/services/test_passive_corruption_flux_service.py`
- **test_bound_delta_floors_fall_at_current_tier_bottom()** (2 connections) — `server/tests/unit/services/test_passive_corruption_flux_service.py`
- **test_should_process_tick()** (2 connections) — `server/tests/unit/services/test_passive_corruption_flux_service.py`
- **FluxRoom** (1 connections)
- *... and 7 more nodes in this community*

## Relationships

- [PassiveCorruptionFluxService](PassiveCorruptionFluxService.md) (11 shared connections)
- [test_passive_corruption_flux_rate_overrides.py](test_passive_corruption_flux_rate_overrides.py.md) (8 shared connections)
- [CorruptionTier](CorruptionTier.md) (6 shared connections)
- [CorruptionService](CorruptionService.md) (5 shared connections)
- [test_first_exposure.py](test_first_exposure.py.md) (3 shared connections)
- [test_scripted_actions.py](test_scripted_actions.py.md) (3 shared connections)
- [player_service.py](player_service.py.md) (2 shared connections)
- [test_spell_effects.py](test_spell_effects.py.md) (2 shared connections)
- [lucidity_registry](lucidity_registry.md) (2 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (1 shared connections)
- [UUID](UUID.md) (1 shared connections)
- [PlayerAggregate](PlayerAggregate.md) (1 shared connections)

## Source Files

- `server/models/corruption.py`
- `server/services/corruption_service.py`
- `server/tests/unit/services/test_passive_corruption_flux_service.py`

## Audit Trail

- EXTRACTED: 104 (92%)
- INFERRED: 9 (8%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*