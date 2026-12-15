# _reset_chat_npc_wiring

> 5 nodes

## Key Concepts

- **_reset_chat_npc_wiring()** (5 connections) — `server/tests/unit/game/test_chat_npc_system.py`
- **reset_npc_spoke_subscription_for_tests()** (4 connections) — `server/game/chat_npc_system.py`
- **fixture** (1 connections)
- **Clear one-shot NPCSpoke subscription guard (unit tests only).** (1 connections) — `server/game/chat_npc_system.py`
- **Keep process-wide chat wiring isolated per test.** (1 connections) — `server/tests/unit/game/test_chat_npc_system.py`

## Relationships

- [test_chat_npc_system.py](test_chat_npc_system.py.md) (4 shared connections)

## Source Files

- `server/game/chat_npc_system.py`
- `server/tests/unit/game/test_chat_npc_system.py`

## Audit Trail

- EXTRACTED: 8 (100%)
- INFERRED: 0 (0%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*