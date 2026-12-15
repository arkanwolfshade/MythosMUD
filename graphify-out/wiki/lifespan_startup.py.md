# lifespan_startup.py

> 99 nodes

## Key Concepts

- **test_lifespan_startup.py** (45 connections) — `server/tests/unit/app/test_lifespan_startup.py`
- **lifespan_startup.py** (43 connections) — `server/app/lifespan_startup.py`
- **asyncio** (18 connections)
- **FastAPI** (16 connections)
- **initialize_container_and_legacy_services()** (14 connections) — `server/app/lifespan_startup.py`
- **FastAPI** (14 connections)
- **test_combat_skill_wiring.py** (14 connections) — `server/tests/unit/container/test_combat_skill_wiring.py`
- **setup_connection_manager()** (12 connections) — `server/app/lifespan_startup.py`
- **initialize_npc_services()** (10 connections) — `server/app/lifespan_startup.py`
- **_attach_combat_service()** (9 connections) — `server/app/lifespan_startup.py`
- **initialize_npc_startup_spawning()** (9 connections) — `server/app/lifespan_startup.py`
- **initialize_nats_and_combat_services()** (8 connections) — `server/app/lifespan_startup.py`
- **_get_item_prototype_entries()** (7 connections) — `server/app/lifespan_startup.py`
- **initialize_chat_service()** (7 connections) — `server/app/lifespan_startup.py`
- **initialize_mythos_time_consumer()** (7 connections) — `server/app/lifespan_startup.py`
- **_validate_npc_services_prerequisites()** (7 connections) — `server/app/lifespan_startup.py`
- **test_initialize_magic_services_wires_the_item_granter_and_the_player_registry()** (7 connections) — `server/tests/unit/app/test_lifespan_startup.py`
- **_get_item_prototype_count()** (6 connections) — `server/app/lifespan_startup.py`
- **_set_legacy_services()** (6 connections) — `server/app/lifespan_startup.py`
- **test_setup_connection_manager()** (6 connections) — `server/tests/unit/app/test_lifespan_startup.py`
- **_ensure_room_cache_before_npc_startup()** (5 connections) — `server/app/lifespan_startup.py`
- **_log_npc_startup_errors()** (5 connections) — `server/app/lifespan_startup.py`
- **_start_nats_message_handler()** (5 connections) — `server/app/lifespan_startup.py`
- **mock_app()** (5 connections) — `server/tests/unit/app/test_lifespan_startup.py`
- **test_initialize_chat_service()** (5 connections) — `server/tests/unit/app/test_lifespan_startup.py`
- *... and 74 more nodes in this community*

## Relationships

- [ApplicationContainer](ApplicationContainer.md) (15 shared connections)
- [CombatService](CombatService.md) (7 shared connections)
- [lifespan.py](lifespan.py.md) (7 shared connections)
- [test_lifespan_event_subscriptions.py](test_lifespan_event_subscriptions.py.md) (6 shared connections)
- [PlayerRegistry](PlayerRegistry.md) (4 shared connections)
- [lifespan_magic.py](lifespan_magic.py.md) (4 shared connections)
- [event_types.py](event_types.py.md) (3 shared connections)
- [ChatService](ChatService.md) (2 shared connections)
- [SpellEffects](SpellEffects.md) (2 shared connections)
- [MagicService](MagicService.md) (2 shared connections)
- [.set_player_skills](set_player_skills.md) (2 shared connections)
- [test_container_bundles.py](test_container_bundles.py.md) (2 shared connections)

## Source Files

- `server/app/lifespan_startup.py`
- `server/tests/unit/app/test_lifespan_startup.py`
- `server/tests/unit/container/test_combat_skill_wiring.py`

## Audit Trail

- EXTRACTED: 256 (97%)
- INFERRED: 7 (3%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*