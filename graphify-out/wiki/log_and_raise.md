# log_and_raise

> 320 nodes

## Key Concepts

- **log_and_raise()** (104 connections) — `server/utils/error_logging.py`
- **get_session_maker()** (80 connections) — `server/database.py`
- **database.py** (77 connections) — `server/database.py`
- **error_logging.py** (60 connections) — `server/utils/error_logging.py`
- **skill_service.py** (35 connections) — `server/game/skill_service.py`
- **DialogueDefinitionRepository** (26 connections) — `server/persistence/repositories/dialogue_definition_repository.py`
- **player_repository.py** (26 connections) — `server/persistence/repositories/player_repository.py`
- **database_config_helpers.py** (24 connections) — `server/database_config_helpers.py`
- **SkillRepository** (23 connections) — `server/persistence/repositories/skill_repository.py`
- **player_spell_repository.py** (23 connections) — `server/persistence/repositories/player_spell_repository.py`
- **player_mute_repository.py** (21 connections) — `server/persistence/repositories/player_mute_repository.py`
- **PlayerSkillRepository** (20 connections) — `server/persistence/repositories/player_skill_repository.py`
- **dialogue_definition_repository.py** (20 connections) — `server/persistence/repositories/dialogue_definition_repository.py`
- **test_dialogue_definition_repository.py** (20 connections) — `server/tests/unit/persistence/repositories/test_dialogue_definition_repository.py`
- **player_skill_repository.py** (19 connections) — `server/persistence/repositories/player_skill_repository.py`
- **profession_repository.py** (18 connections) — `server/persistence/repositories/profession_repository.py`
- **skill_repository.py** (18 connections) — `server/persistence/repositories/skill_repository.py`
- **test_profession_repository.py** (18 connections) — `server/tests/unit/persistence/repositories/test_profession_repository.py`
- **PlayerSpell** (17 connections) — `server/models/player_spells.py`
- **repositories/__init__.py** (17 connections) — `server/persistence/repositories/__init__.py`
- **emote_service.py** (16 connections) — `server/game/emote_service.py`
- **quest_definition_repository.py** (16 connections) — `server/persistence/repositories/quest_definition_repository.py`
- **test_skill_repository.py** (16 connections) — `server/tests/unit/persistence/repositories/test_skill_repository.py`
- **._initialize_database()** (15 connections) — `server/database.py`
- **async_persistence_direct_queries.py** (15 connections) — `server/async_persistence_direct_queries.py`
- *... and 295 more nodes in this community*

## Relationships

- [DatabaseError](DatabaseError.md) (69 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (44 shared connections)
- [server/models/__init__.py](server-models-__init__.py.md) (31 shared connections)
- [test_database_extended.py](test_database_extended.py.md) (19 shared connections)
- [PlayerMute](PlayerMute.md) (11 shared connections)
- [test_error_logging.py](test_error_logging.py.md) (11 shared connections)
- [DatabaseManager](DatabaseManager.md) (10 shared connections)
- [ContainerServiceError](ContainerServiceError.md) (10 shared connections)
- [container_query_helpers_async.py](container_query_helpers_async.py.md) (9 shared connections)
- [test_container_persistence_extended_row_helpers.py](test_container_persistence_extended_row_helpers.py.md) (9 shared connections)
- [PlayerRepository](PlayerRepository.md) (9 shared connections)
- [.set_player_skills](set_player_skills.md) (8 shared connections)

## Source Files

- `e2e-tests/load-tests/get_invite_codes.py`
- `server/async_persistence_direct_queries.py`
- `server/database.py`
- `server/database_config_helpers.py`
- `server/game/emote_service.py`
- `server/game/skill_service.py`
- `server/models/dialogue.py`
- `server/models/player_spells.py`
- `server/persistence/repositories/__init__.py`
- `server/persistence/repositories/dialogue_definition_repository.py`
- `server/persistence/repositories/emote_repository.py`
- `server/persistence/repositories/player_effect_repository.py`
- `server/persistence/repositories/player_mute_repository.py`
- `server/persistence/repositories/player_repository.py`
- `server/persistence/repositories/player_repository_candidates.py`
- `server/persistence/repositories/player_skill_repository.py`
- `server/persistence/repositories/player_spell_repository.py`
- `server/persistence/repositories/profession_repository.py`
- `server/persistence/repositories/quest_definition_repository.py`
- `server/persistence/repositories/skill_repository.py`

## Audit Trail

- EXTRACTED: 1025 (95%)
- INFERRED: 59 (5%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*