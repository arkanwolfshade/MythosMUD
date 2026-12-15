# test_container_bundles.py

> 139 nodes

## Key Concepts

- **test_container_bundles.py** (86 connections) — `server/tests/unit/container/test_container_bundles.py`
- **GameBundle** (46 connections) — `server/container/bundles/game.py`
- **CombatBundle** (40 connections) — `server/container/bundles/combat.py`
- **asyncio** (28 connections)
- **NPCBundle** (18 connections) — `server/container/bundles/npc.py`
- **.initialize()** (16 connections) — `server/container/bundles/combat.py`
- **._init_player_quest_layer()** (12 connections) — `server/container/bundles/game.py`
- **.initialize()** (12 connections) — `server/container/bundles/game.py`
- **make_lucidity_adjuster()** (9 connections) — `server/container/bundles/combat.py`
- **_flatten_bundle()** (9 connections) — `server/container/main.py`
- **_run_failover()** (8 connections) — `server/tests/unit/container/test_container_bundles.py`
- **_FailoverRespawn** (7 connections) — `server/tests/unit/container/test_container_bundles.py`
- **.initialize_nats_combat()** (7 connections) — `server/container/bundles/combat.py`
- **make_lucidity_reader()** (7 connections) — `server/container/bundles/combat.py`
- **._init_movement_layer()** (7 connections) — `server/container/bundles/game.py`
- **._initialize_primary_bundles()** (7 connections) — `server/container/main.py`
- **._initialize_item_services()** (6 connections) — `server/container/bundles/game.py`
- **.initialize()** (6 connections) — `server/container/bundles/npc.py`
- **test_lucidity_adjuster_applies_through_lucidity_service_on_the_player_registry()** (6 connections) — `server/tests/unit/container/test_container_bundles.py`
- **test_time_bundle_attrs_flatten_onto_container()** (6 connections) — `server/tests/unit/container/test_container_bundles.py`
- **._create_combat_service_with_nats()** (5 connections) — `server/container/bundles/combat.py`
- **._require_core_services()** (5 connections) — `server/container/bundles/game.py`
- **._create_npc_services()** (5 connections) — `server/container/bundles/npc.py`
- **_patch_temporal_construction()** (5 connections) — `server/tests/unit/container/test_container_bundles.py`
- **test_combat_bundle_sanitarium_failover_callback()** (5 connections) — `server/tests/unit/container/test_container_bundles.py`
- *... and 114 more nodes in this community*

## Relationships

- [ApplicationContainer](ApplicationContainer.md) (44 shared connections)
- [lifespan_magic.py](lifespan_magic.py.md) (13 shared connections)
- [PlayerRegistry](PlayerRegistry.md) (6 shared connections)
- [player_snapshot.py](player_snapshot.py.md) (5 shared connections)
- [lucidity_registry](lucidity_registry.md) (5 shared connections)
- [PlayerRespawnService](PlayerRespawnService.md) (4 shared connections)
- [PlayerMute](PlayerMute.md) (4 shared connections)
- [FakeDatabase](FakeDatabase.md) (4 shared connections)
- [MovementService](MovementService.md) (4 shared connections)
- [NPCBase](NPCBase.md) (4 shared connections)
- [PlayerAggregate](PlayerAggregate.md) (4 shared connections)
- [test_combat_first_exposure_wiring.py](test_combat_first_exposure_wiring.py.md) (2 shared connections)

## Source Files

- `server/container/bundles/combat.py`
- `server/container/bundles/game.py`
- `server/container/bundles/npc.py`
- `server/container/main.py`
- `server/dependencies.py`
- `server/tests/unit/container/test_container_bundles.py`
- `server/tests/unit/container/test_realtime_bundle_nats.py`

## Audit Trail

- EXTRACTED: 321 (86%)
- INFERRED: 51 (14%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*