# test_seed_e2e_users.py

> 19 nodes

## Key Concepts

- **test_seed_e2e_users.py** (9 connections) — `server/tests/unit/scripts/test_seed_e2e_users.py`
- **_RecordingConnection** (7 connections) — `server/tests/unit/scripts/test_seed_e2e_users.py`
- **_load_script()** (7 connections) — `server/tests/unit/scripts/test_seed_e2e_users.py`
- **_SeedScript** (4 connections) — `server/tests/unit/scripts/test_seed_e2e_users.py`
- **test_reseeding_a_deleted_character_reuses_its_player_id()** (4 connections) — `server/tests/unit/scripts/test_seed_e2e_users.py`
- **test_the_positional_upsert_matches_the_procedure_the_server_calls()** (4 connections) — `server/tests/unit/scripts/test_seed_e2e_users.py`
- **test_ids_are_stable_across_imports()** (3 connections) — `server/tests/unit/scripts/test_seed_e2e_users.py`
- **test_ids_are_distinct_per_account_and_kind()** (2 connections) — `server/tests/unit/scripts/test_seed_e2e_users.py`
- **.execute()** (1 connections) — `server/tests/unit/scripts/test_seed_e2e_users.py`
- **.fetchrow()** (1 connections) — `server/tests/unit/scripts/test_seed_e2e_users.py`
- **.__init__()** (1 connections) — `server/tests/unit/scripts/test_seed_e2e_users.py`
- **Protocol** (1 connections)
- **Regression tests for scripts/seed_e2e_users.py deterministic account ids…** (1 connections) — `server/tests/unit/scripts/test_seed_e2e_users.py`
- **The seed calls upsert_player by position: one argument per $n, as many as the…** (1 connections) — `server/tests/unit/scripts/test_seed_e2e_users.py`
- **Attributes of scripts/seed_e2e_users.py read after dynamic import (not on the…** (1 connections) — `server/tests/unit/scripts/test_seed_e2e_users.py`
- **Import a fresh copy of the script, like a new seed process would.** (1 connections) — `server/tests/unit/scripts/test_seed_e2e_users.py`
- **Stands in for asyncpg.Connection: no existing character, records every…** (1 connections) — `server/tests/unit/scripts/test_seed_e2e_users.py`
- **A fresh process (fresh import) must derive the same ids, or a re-seed creates…** (1 connections) — `server/tests/unit/scripts/test_seed_e2e_users.py`
- **The #969 scenario: the character row is gone, the seed recreates it, the…** (1 connections) — `server/tests/unit/scripts/test_seed_e2e_users.py`

## Relationships

- [PlayerSavePreparer](PlayerSavePreparer.md) (1 shared connections)

## Source Files

- `server/tests/unit/scripts/test_seed_e2e_users.py`

## Audit Trail

- EXTRACTED: 26 (100%)
- INFERRED: 0 (0%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*