# TargetType

> 130 nodes

## Key Concepts

- **TargetResolutionService** (52 connections) — `server/services/target_resolution_service.py`
- **test_target_resolution_service.py** (42 connections) — `server/tests/unit/services/test_target_resolution_service.py`
- **target_resolution_service.py** (22 connections) — `server/services/target_resolution_service.py`
- **asyncio** (21 connections)
- **.resolve_target()** (9 connections) — `server/services/target_resolution_service.py`
- **._gather_room_target_matches()** (8 connections) — `server/services/target_resolution_service.py`
- **._search_npcs_in_room()** (8 connections) — `server/services/target_resolution_service.py`
- **PersistenceProtocol** (7 connections) — `server/services/target_resolution_service.py`
- **TargetMatch** (7 connections)
- **UUID** (7 connections)
- **._get_player_from_persistence()** (6 connections) — `server/services/target_resolution_service.py`
- **._match_npcs_by_name()** (6 connections) — `server/services/target_resolution_service.py`
- **._search_phantoms_in_room()** (6 connections) — `server/services/target_resolution_service.py`
- **._search_players_in_room()** (6 connections) — `server/services/target_resolution_service.py`
- **._validate_player_and_room()** (6 connections) — `server/services/target_resolution_service.py`
- **PlayerServiceProtocol** (5 connections) — `server/services/target_resolution_service.py`
- **.__init__()** (5 connections) — `server/game/magic/spell_targeting.py`
- **.get_room()** (5 connections) — `server/services/e2e_player_support.py`
- **._add_disambiguation_suffixes()** (5 connections) — `server/services/target_resolution_service.py`
- **._build_target_result()** (5 connections) — `server/services/target_resolution_service.py`
- **._fetch_players_in_room()** (5 connections) — `server/services/target_resolution_service.py`
- **._load_npc_ids_with_room_fallback()** (5 connections) — `server/services/target_resolution_service.py`
- **._validate_room_exists_async()** (5 connections) — `server/services/target_resolution_service.py`
- **.get_player_by_id()** (4 connections) — `server/services/target_resolution_service.py`
- **.get_players_in_room()** (4 connections) — `server/services/target_resolution_service.py`
- *... and 105 more nodes in this community*

## Relationships

- [PlayerSnapshot](PlayerSnapshot.md) (6 shared connections)
- [test_spell_targeting.py](test_spell_targeting.py.md) (6 shared connections)
- [lifespan_magic.py](lifespan_magic.py.md) (5 shared connections)
- [SpellTargetingService](SpellTargetingService.md) (4 shared connections)
- [test_follow_commands_registry.py](test_follow_commands_registry.py.md) (3 shared connections)
- [party_commands.py](party_commands.py.md) (3 shared connections)
- [handle_teach_command](handle_teach_command.md) (3 shared connections)
- [combat_assist.py](combat_assist.py.md) (3 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (3 shared connections)
- [LoggedHTTPException](LoggedHTTPException.md) (3 shared connections)
- [CombatCommandHandler](CombatCommandHandler.md) (2 shared connections)
- [test_utility_threat.py](test_utility_threat.py.md) (2 shared connections)

## Source Files

- `server/game/magic/spell_targeting.py`
- `server/services/e2e_player_support.py`
- `server/services/target_resolution_service.py`
- `server/tests/unit/services/test_target_resolution_service.py`

## Audit Trail

- EXTRACTED: 236 (91%)
- INFERRED: 23 (9%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*