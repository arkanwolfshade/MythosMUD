# _combat

> 16 nodes

## Key Concepts

- **FakeNpcService** (11 connections) — `server/tests/unit/services/test_combat_npc_disengage.py`
- **_combat()** (11 connections) — `server/tests/unit/services/test_combat_npc_disengage.py`
- **test_disengage_ends_a_combat_the_npc_was_pulled_into_while_it_withdrew()** (11 connections) — `server/tests/unit/services/test_combat_npc_disengage.py`
- **test_disengage_ends_the_combat_before_announcing_it()** (11 connections) — `server/tests/unit/services/test_combat_npc_disengage.py`
- **_service()** (10 connections) — `server/tests/unit/services/test_combat_npc_disengage.py`
- **test_disengage_announces_ends_the_combat_and_despawns_the_npc()** (9 connections) — `server/tests/unit/services/test_combat_npc_disengage.py`
- **test_disengage_ends_combat_but_cannot_despawn_an_npc_with_no_string_id()** (9 connections) — `server/tests/unit/services/test_combat_npc_disengage.py`
- **test_disengage_uses_the_default_line_when_the_npc_declares_none()** (9 connections) — `server/tests/unit/services/test_combat_npc_disengage.py`
- **FakeLifecycle** (8 connections) — `server/tests/unit/services/test_combat_npc_disengage.py`
- **FakeMessaging** (8 connections) — `server/tests/unit/services/test_combat_npc_disengage.py`
- **asyncio** (8 connections)
- **test_disengage_still_ends_combat_without_messaging_or_a_lifecycle_manager()** (6 connections) — `server/tests/unit/services/test_combat_npc_disengage.py`
- **.get_messaging_integration()** (2 connections) — `server/tests/unit/services/test_combat_npc_disengage.py`
- **.despawn_npc()** (1 connections) — `server/tests/unit/services/test_combat_npc_disengage.py`
- **The NPC thread's own attack can open a second combat after the first ends and…** (1 connections) — `server/tests/unit/services/test_combat_npc_disengage.py`
- **A client acting on the line (e.g. `go east`) must find the server already out…** (1 connections) — `server/tests/unit/services/test_combat_npc_disengage.py`

## Relationships

- [test_combat_npc_disengage.py](test_combat_npc_disengage.py.md) (24 shared connections)
- [FakeCombatService](FakeCombatService.md) (10 shared connections)
- [disengage](disengage.md) (7 shared connections)
- [CombatService](CombatService.md) (3 shared connections)

## Source Files

- `server/tests/unit/services/test_combat_npc_disengage.py`

## Audit Trail

- EXTRACTED: 77 (96%)
- INFERRED: 3 (4%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*