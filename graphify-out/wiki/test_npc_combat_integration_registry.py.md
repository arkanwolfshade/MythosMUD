# test_npc_combat_integration_registry.py

> 39 nodes

## Key Concepts

- **test_npc_combat_integration_registry.py** (35 connections) — `server/tests/unit/npc/test_npc_combat_integration_registry.py`
- **_integration()** (19 connections) — `server/tests/unit/npc/test_npc_combat_integration_registry.py`
- **asyncio** (14 connections)
- **_stranger()** (12 connections) — `server/tests/unit/npc/test_npc_combat_integration_registry.py`
- **_player()** (9 connections) — `server/tests/unit/npc/test_npc_combat_integration_registry.py`
- **_Mechanics** (7 connections) — `server/tests/unit/npc/test_npc_combat_integration_registry.py`
- **_Publisher** (6 connections) — `server/tests/unit/npc/test_npc_combat_integration_registry.py`
- **test_a_killer_that_is_not_a_player_gets_no_kill_effects()** (6 connections) — `server/tests/unit/npc/test_npc_combat_integration_registry.py`
- **test_a_player_killer_gets_the_kill_effects()** (6 connections) — `server/tests/unit/npc/test_npc_combat_integration_registry.py`
- **test_npc_attack_only_proceeds_while_the_player_is_above_zero_dp()** (6 connections) — `server/tests/unit/npc/test_npc_combat_integration_registry.py`
- **_Bus** (5 connections) — `server/tests/unit/npc/test_npc_combat_integration_registry.py`
- **test_a_direct_attack_on_a_non_player_publishes_no_player_events()** (5 connections) — `server/tests/unit/npc/test_npc_combat_integration_registry.py`
- **test_a_direct_attack_on_a_player_publishes_its_dp_update_and_the_attack_to_nats()** (5 connections) — `server/tests/unit/npc/test_npc_combat_integration_registry.py`
- **test_a_validation_error_while_reading_the_player_applies_nothing()** (5 connections) — `server/tests/unit/npc/test_npc_combat_integration_registry.py`
- **test_an_attribute_error_while_reading_the_player_is_raised()** (5 connections) — `server/tests/unit/npc/test_npc_combat_integration_registry.py`
- **test_npc_attack_on_an_unknown_player_is_not_blocked()** (5 connections) — `server/tests/unit/npc/test_npc_combat_integration_registry.py`
- **test_a_player_target_gets_player_combat_effects()** (4 connections) — `server/tests/unit/npc/test_npc_combat_integration_registry.py`
- **test_a_target_that_is_not_a_player_takes_npc_style_effects()** (4 connections) — `server/tests/unit/npc/test_npc_combat_integration_registry.py`
- **test_combat_stats_are_empty_when_reading_the_player_fails()** (4 connections) — `server/tests/unit/npc/test_npc_combat_integration_registry.py`
- **test_combat_stats_of_a_player_come_from_the_registry()** (4 connections) — `server/tests/unit/npc/test_npc_combat_integration_registry.py`
- **test_combat_stats_of_an_entity_that_is_not_a_player_fall_back_to_the_npcs_own()** (4 connections) — `server/tests/unit/npc/test_npc_combat_integration_registry.py`
- **test_reading_a_player_without_a_registry_refuses_instead_of_reading_around_it()** (3 connections) — `server/tests/unit/npc/test_npc_combat_integration_registry.py`
- **.publish_player_attacked()** (2 connections) — `server/tests/unit/npc/test_npc_combat_integration_registry.py`
- **UUID** (2 connections)
- **.__init__()** (1 connections) — `server/tests/unit/npc/test_npc_combat_integration_registry.py`
- *... and 14 more nodes in this community*

## Relationships

- [LucidityHarness](LucidityHarness.md) (4 shared connections)
- [GameMechanicsService](GameMechanicsService.md) (4 shared connections)
- [NPCCombatIntegration](NPCCombatIntegration.md) (3 shared connections)
- [lucidity_registry](lucidity_registry.md) (3 shared connections)
- [AsyncPersistenceLayer](AsyncPersistenceLayer.md) (2 shared connections)
- [ValidationError](ValidationError.md) (2 shared connections)
- [AttributeError](AttributeError.md) (1 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (1 shared connections)
- [test_combat_event_publisher.py](test_combat_event_publisher.py.md) (1 shared connections)
- [event_types.py](event_types.py.md) (1 shared connections)
- [DatabaseError](DatabaseError.md) (1 shared connections)
- [PlayerAggregate](PlayerAggregate.md) (1 shared connections)

## Source Files

- `server/tests/unit/npc/test_npc_combat_integration_registry.py`

## Audit Trail

- EXTRACTED: 101 (94%)
- INFERRED: 7 (6%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*