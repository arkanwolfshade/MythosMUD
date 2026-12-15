# lifespan_magic.py

> 77 nodes

## Key Concepts

- **lifespan_magic.py** (34 connections) — `server/app/lifespan_magic.py`
- **test_magic_registry_wiring.py** (26 connections) — `server/tests/unit/container/test_magic_registry_wiring.py`
- **MPRegenerationService** (25 connections) — `server/game/magic/mp_regeneration_service.py`
- **SpellEffectsDeps** (24 connections) — `server/game/magic/spell_effects.py`
- **magic.py** (22 connections) — `server/container/bundles/magic.py`
- **initialize_magic_services()** (16 connections) — `server/app/lifespan_magic.py`
- **MagicBundle** (15 connections) — `server/container/bundles/magic.py`
- **_create_registry_and_targeting()** (15 connections) — `server/container/bundles/magic.py`
- **_create_learning_mp_regen_and_magic()** (13 connections) — `server/container/bundles/magic.py`
- **_initialize_spell_effects()** (12 connections) — `server/app/lifespan_magic.py`
- **_initialize_magic_service()** (10 connections) — `server/app/lifespan_magic.py`
- **test_the_bundle_wires_regeneration_and_spell_costs_onto_the_registry()** (9 connections) — `server/tests/unit/container/test_magic_registry_wiring.py`
- **FastAPI** (9 connections)
- **_initialize_mp_regeneration_service()** (8 connections) — `server/app/lifespan_magic.py`
- **_initialize_spell_learning_service()** (8 connections) — `server/app/lifespan_magic.py`
- **_initialize_spell_targeting_service()** (8 connections) — `server/app/lifespan_magic.py`
- **.process_tick_regeneration()** (8 connections) — `server/game/magic/mp_regeneration_service.py`
- **test_the_bundle_gives_spell_effects_the_registry()** (8 connections) — `server/tests/unit/container/test_magic_registry_wiring.py`
- **._restore()** (7 connections) — `server/game/magic/mp_regeneration_service.py`
- **.combat_service()** (7 connections) — `server/game/magic/spell_effects.py`
- **_container()** (7 connections) — `server/tests/unit/container/test_magic_registry_wiring.py`
- **_harness()** (7 connections) — `server/tests/unit/container/test_magic_registry_wiring.py`
- **test_the_lifespan_wires_regeneration_onto_the_registry()** (7 connections) — `server/tests/unit/container/test_magic_registry_wiring.py`
- **UUID** (7 connections)
- **_initialize_spell_registry()** (6 connections) — `server/app/lifespan_magic.py`
- *... and 52 more nodes in this community*

## Relationships

- [ApplicationContainer](ApplicationContainer.md) (20 shared connections)
- [test_container_bundles.py](test_container_bundles.py.md) (13 shared connections)
- [player_service.py](player_service.py.md) (13 shared connections)
- [SpellEffects](SpellEffects.md) (13 shared connections)
- [test_spell_effects.py](test_spell_effects.py.md) (7 shared connections)
- [MagicService](MagicService.md) (7 shared connections)
- [PlayerMpService](PlayerMpService.md) (6 shared connections)
- [LoggedHTTPException](LoggedHTTPException.md) (5 shared connections)
- [TargetType](TargetType.md) (5 shared connections)
- [SpellTargetingService](SpellTargetingService.md) (5 shared connections)
- [lifespan_startup.py](lifespan_startup.py.md) (4 shared connections)
- [SpellLearningService](SpellLearningService.md) (4 shared connections)

## Source Files

- `server/app/lifespan_magic.py`
- `server/container/bundles/magic.py`
- `server/game/magic/mp_regeneration_service.py`
- `server/game/magic/spell_effects.py`
- `server/tests/unit/container/test_container_bundles.py`
- `server/tests/unit/container/test_magic_registry_wiring.py`

## Audit Trail

- EXTRACTED: 241 (85%)
- INFERRED: 43 (15%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*