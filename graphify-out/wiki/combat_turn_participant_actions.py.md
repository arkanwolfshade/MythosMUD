# combat_turn_participant_actions.py

> 71 nodes

## Key Concepts

- **combat_turn_participant_actions.py** (50 connections) — `server/services/combat_turn_participant_actions.py`
- **test_combat_turn_player_turn.py** (18 connections) — `server/tests/unit/services/test_combat_turn_player_turn.py`
- **process_player_turn()** (16 connections) — `server/services/combat_turn_participant_actions.py`
- **test_combat_turn_participant_actions.py** (12 connections) — `server/tests/unit/services/test_combat_turn_participant_actions.py`
- **_resolve_npc_target()** (11 connections) — `server/services/combat_turn_participant_actions.py`
- **_weapon_damage_from_equipped_player()** (11 connections) — `server/services/combat_turn_participant_actions.py`
- **process_npc_turn()** (10 connections) — `server/services/combat_turn_participant_actions.py`
- **_p()** (10 connections) — `server/tests/unit/services/test_combat_turn_player_turn.py`
- **_get_combat_container_services()** (9 connections) — `server/services/combat_turn_participant_actions.py`
- **resolve_player_attack_damage()** (9 connections) — `server/services/combat_turn_participant_actions.py`
- **_combat()** (9 connections) — `server/tests/unit/services/test_combat_turn_player_turn.py`
- **get_npc_current_target()** (8 connections) — `server/services/aggro_threat.py`
- **_service()** (8 connections) — `server/tests/unit/services/test_combat_turn_player_turn.py`
- **test_automatic_attack_lands_on_the_npc_not_the_ally()** (8 connections) — `server/tests/unit/services/test_combat_turn_player_turn.py`
- **_execute_npc_attack()** (7 connections) — `server/services/combat_turn_participant_actions.py`
- **_execute_player_attack()** (7 connections) — `server/services/combat_turn_participant_actions.py`
- **_select_npc_target()** (7 connections) — `server/services/combat_turn_participant_actions.py`
- **_result()** (7 connections) — `server/tests/unit/services/test_combat_turn_player_turn.py`
- **test_a_casting_player_skips_the_automatic_attack()** (7 connections) — `server/tests/unit/services/test_combat_turn_player_turn.py`
- **test_a_failed_automatic_attack_still_spends_the_turn()** (7 connections) — `server/tests/unit/services/test_combat_turn_player_turn.py`
- **test_an_error_during_the_player_turn_is_contained()** (7 connections) — `server/tests/unit/services/test_combat_turn_player_turn.py`
- **test_automatic_attack_follows_the_tracked_target()** (7 connections) — `server/tests/unit/services/test_combat_turn_player_turn.py`
- **test_no_automatic_attack_when_no_foe_is_left()** (7 connections) — `server/tests/unit/services/test_combat_turn_player_turn.py`
- **_should_skip_for_casting()** (6 connections) — `server/services/combat_turn_participant_actions.py`
- **test_process_npc_turn_calls_process_attack_when_target_resolved()** (6 connections) — `server/tests/unit/services/test_combat_turn_participant_actions.py`
- *... and 46 more nodes in this community*

## Relationships

- [CombatParticipant](CombatParticipant.md) (34 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (9 shared connections)
- [CombatService](CombatService.md) (8 shared connections)
- [aggro_threat.py](aggro_threat.py.md) (7 shared connections)
- [resolve_weapon_attack_from_equipped](resolve_weapon_attack_from_equipped.md) (7 shared connections)
- [models/combat.py](models-combat.py.md) (7 shared connections)
- [AsyncPersistenceLayer](AsyncPersistenceLayer.md) (5 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (4 shared connections)
- [test_nats_message_handler.py](test_nats_message_handler.py.md) (4 shared connections)
- [test_n_player_combat.py](test_n_player_combat.py.md) (3 shared connections)
- [resolve_npc_attack_damage](resolve_npc_attack_damage.md) (2 shared connections)
- [LoggedHTTPException](LoggedHTTPException.md) (2 shared connections)

## Source Files

- `server/services/aggro_threat.py`
- `server/services/combat_turn_participant_actions.py`
- `server/tests/unit/services/test_combat_turn_participant_actions.py`
- `server/tests/unit/services/test_combat_turn_player_turn.py`

## Audit Trail

- EXTRACTED: 210 (92%)
- INFERRED: 18 (8%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*