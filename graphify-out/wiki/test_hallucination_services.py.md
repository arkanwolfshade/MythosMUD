# test_hallucination_services.py

> 60 nodes

## Key Concepts

- **test_hallucination_services.py** (29 connections) — `server/tests/unit/services/test_hallucination_services.py`
- **HallucinationFrequencyService** (22 connections) — `server/services/hallucination_frequency_service.py`
- **hallucination_frequency_service.py** (11 connections) — `server/services/hallucination_frequency_service.py`
- **asyncio** (10 connections)
- **_mock_rng()** (9 connections) — `server/tests/unit/services/test_hallucination_services.py`
- **.should_trigger_hallucination()** (7 connections) — `server/services/hallucination_frequency_service.py`
- **.check_time_based_hallucination()** (6 connections) — `server/services/hallucination_frequency_service.py`
- **._time_based_hallucination_due()** (6 connections) — `server/services/hallucination_frequency_service.py`
- **test_hallucination_frequency_time_based_cooldown_active()** (6 connections) — `server/tests/unit/services/test_hallucination_services.py`
- **test_hallucination_frequency_time_based_triggers_and_sets_cooldown()** (6 connections) — `server/tests/unit/services/test_hallucination_services.py`
- **.check_room_entry_hallucination()** (5 connections) — `server/services/hallucination_frequency_service.py`
- **test_check_time_based_delegates_to_should_trigger()** (5 connections) — `server/tests/unit/services/test_hallucination_services.py`
- **test_hallucination_frequency_a_miss_starts_no_timer()** (5 connections) — `server/tests/unit/services/test_hallucination_services.py`
- **test_hallucination_frequency_room_entry_roll()** (5 connections) — `server/tests/unit/services/test_hallucination_services.py`
- **test_hallucination_frequency_without_a_registry_or_player_returns_false()** (5 connections) — `server/tests/unit/services/test_hallucination_services.py`
- **UUID** (5 connections)
- **test_check_room_entry_delegates_to_should_trigger()** (4 connections) — `server/tests/unit/services/test_hallucination_services.py`
- **test_hallucination_frequency_time_based_requires_session()** (4 connections) — `server/tests/unit/services/test_hallucination_services.py`
- **test_hallucination_frequency_unknown_tier()** (4 connections) — `server/tests/unit/services/test_hallucination_services.py`
- **test_hallucination_frequency_wrong_trigger_type()** (4 connections) — `server/tests/unit/services/test_hallucination_services.py`
- **test_fake_hallucination_select_type()** (3 connections) — `server/tests/unit/services/test_hallucination_services.py`
- **test_phantom_generate_name()** (3 connections) — `server/tests/unit/services/test_hallucination_services.py`
- **test_phantom_should_spawn_fractured()** (3 connections) — `server/tests/unit/services/test_hallucination_services.py`
- **.__init__()** (2 connections) — `server/services/hallucination_frequency_service.py`
- **test_fake_hallucination_generate_npc_tell()** (2 connections) — `server/tests/unit/services/test_hallucination_services.py`
- *... and 35 more nodes in this community*

## Relationships

- [lucidity_registry](lucidity_registry.md) (6 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (4 shared connections)
- [PlayerRegistry](PlayerRegistry.md) (4 shared connections)
- [PlayerRespawnService](PlayerRespawnService.md) (3 shared connections)
- [hallucinations.py](hallucinations.py.md) (2 shared connections)
- [models/lucidity.py](models-lucidity.py.md) (2 shared connections)
- [PlayerAggregate](PlayerAggregate.md) (2 shared connections)
- [MovementService](MovementService.md) (1 shared connections)
- [HallucinationRng](HallucinationRng.md) (1 shared connections)
- [LucidityService](LucidityService.md) (1 shared connections)

## Source Files

- `server/services/hallucination_frequency_service.py`
- `server/tests/unit/services/test_hallucination_services.py`

## Audit Trail

- EXTRACTED: 109 (92%)
- INFERRED: 10 (8%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*