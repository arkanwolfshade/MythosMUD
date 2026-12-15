# CombatParticipant

> 267 nodes

## Key Concepts

- **CombatParticipant** (195 connections) — `server/models/combat.py`
- **CombatInstance** (168 connections) — `server/models/combat.py`
- **test_combat.py** (63 connections) — `server/tests/unit/models/test_combat.py`
- **CombatAttackHandler** (46 connections) — `server/services/combat_attack_handler.py`
- **test_combat_attack_handler.py** (39 connections) — `server/tests/unit/services/test_combat_attack_handler.py`
- **combat_service_attack.py** (32 connections) — `server/services/combat_service_attack.py`
- **CombatResult** (16 connections) — `server/models/combat.py`
- **finalize_attack_result()** (9 connections) — `server/services/combat_service_attack.py`
- **CombatInstance** (9 connections)
- **.apply_player_hit()** (8 connections) — `server/services/combat_attack_handler.py`
- **.validate_and_get_combat_participants()** (8 connections) — `server/services/combat_attack_handler.py`
- **_bind_get_combat_by_participant()** (8 connections) — `server/tests/unit/services/test_combat_attack_handler.py`
- **UUID** (8 connections)
- **CombatParticipant** (8 connections)
- **._apply_damage()** (7 connections) — `server/services/combat_attack_handler.py`
- **validate_melee_location()** (7 connections) — `server/services/combat_service_attack.py`
- **validate_melee_or_end_combat()** (7 connections) — `server/services/combat_service_attack.py`
- **test_apply_attack_damage()** (7 connections) — `server/tests/unit/services/test_combat_attack_handler.py`
- **test_validate_and_get_combat_participants_attacker_not_found()** (7 connections) — `server/tests/unit/services/test_combat_attack_handler.py`
- **test_validate_and_get_combat_participants_success()** (7 connections) — `server/tests/unit/services/test_combat_attack_handler.py`
- **test_validate_and_get_combat_participants_target_dead()** (7 connections) — `server/tests/unit/services/test_combat_attack_handler.py`
- **test_validate_and_get_combat_participants_target_not_found()** (7 connections) — `server/tests/unit/services/test_combat_attack_handler.py`
- **asyncio** (7 connections)
- **_get_default_damage()** (6 connections) — `server/models/combat.py`
- **.apply_attack_damage()** (6 connections) — `server/services/combat_attack_handler.py`
- *... and 242 more nodes in this community*

## Relationships

- [SuccessLevel](SuccessLevel.md) (39 shared connections)
- [models/combat.py](models-combat.py.md) (34 shared connections)
- [aggro_threat.py](aggro_threat.py.md) (34 shared connections)
- [combat_turn_participant_actions.py](combat_turn_participant_actions.py.md) (34 shared connections)
- [combat_service_npc.py](combat_service_npc.py.md) (33 shared connections)
- [CombatEventHandler](CombatEventHandler.md) (17 shared connections)
- [test_n_player_combat.py](test_n_player_combat.py.md) (16 shared connections)
- [CombatService](CombatService.md) (14 shared connections)
- [test_utility_threat.py](test_utility_threat.py.md) (13 shared connections)
- [player_snapshot.py](player_snapshot.py.md) (12 shared connections)
- [test_combat_flee_helpers.py](test_combat_flee_helpers.py.md) (8 shared connections)
- [test_combat_service.py](test_combat_service.py.md) (7 shared connections)

## Source Files

- `server/models/combat.py`
- `server/services/combat_attack_handler.py`
- `server/services/combat_cleanup_handler.py`
- `server/services/combat_service_attack.py`
- `server/tests/unit/models/test_combat.py`
- `server/tests/unit/services/test_combat_attack_handler.py`
- `server/tests/unit/services/test_damage_grace_period.py`

## Audit Trail

- EXTRACTED: 748 (95%)
- INFERRED: 36 (5%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*