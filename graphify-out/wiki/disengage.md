# disengage

> 16 nodes

## Key Concepts

- **disengage()** (15 connections) — `server/services/combat_npc_disengage.py`
- **combat_npc_disengage.py** (13 connections) — `server/services/combat_npc_disengage.py`
- **npc_lifecycle_manager()** (8 connections) — `server/services/combat_npc_disengage.py`
- **NpcDespawner** (7 connections) — `server/services/combat_npc_disengage.py`
- **_announce()** (5 connections) — `server/services/combat_npc_disengage.py`
- **_despawn()** (5 connections) — `server/services/combat_npc_disengage.py`
- **CombatParticipant** (5 connections)
- **test_the_lifecycle_resolver_reads_the_manager_off_the_app_container()** (3 connections) — `server/tests/unit/services/test_combat_npc_disengage.py`
- **.despawn_npc()** (2 connections) — `server/services/combat_npc_disengage.py`
- **CombatInstance** (2 connections)
- **Protocol** (1 connections)
- **NPC disengage: an NPC that breaks off a fight once its target is hurt enough.…** (1 connections) — `server/services/combat_npc_disengage.py`
- **The slice of NPCLifecycleManager that disengage drives.** (1 connections) — `server/services/combat_npc_disengage.py`
- **Despawn an NPC instance by its string id.** (1 connections) — `server/services/combat_npc_disengage.py`
- **The NPC lifecycle manager from the app container the combat config points at,…** (1 connections) — `server/services/combat_npc_disengage.py`
- **End the combat, announce it, and despawn the NPC. The combat ends before the…** (1 connections) — `server/services/combat_npc_disengage.py`

## Relationships

- [_combat](_combat.md) (7 shared connections)
- [test_combat_npc_disengage.py](test_combat_npc_disengage.py.md) (7 shared connections)
- [CombatService](CombatService.md) (4 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (2 shared connections)
- [test_shutdown_sequence.py](test_shutdown_sequence.py.md) (1 shared connections)
- [NPCCombatIntegration](NPCCombatIntegration.md) (1 shared connections)
- [e2e_player_support.py](e2e_player_support.py.md) (1 shared connections)
- [.container](container.md) (1 shared connections)
- [models/combat.py](models-combat.py.md) (1 shared connections)

## Source Files

- `server/services/combat_npc_disengage.py`
- `server/tests/unit/services/test_combat_npc_disengage.py`

## Audit Trail

- EXTRACTED: 41 (85%)
- INFERRED: 7 (15%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*