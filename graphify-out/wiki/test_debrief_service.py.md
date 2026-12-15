# test_debrief_service.py

> 26 nodes

## Key Concepts

- **test_debrief_service.py** (28 connections) — `server/tests/unit/services/test_debrief_service.py`
- **Rig** (18 connections) — `server/tests/unit/services/test_debrief_service.py`
- **debrief()** (15 connections) — `server/tests/unit/services/test_debrief_service.py`
- **asyncio** (8 connections)
- **test_a_pending_debrief_recaps_concludes_and_clears_the_flag()** (7 connections) — `server/tests/unit/services/test_debrief_service.py`
- **test_a_failure_while_completing_rolls_back_and_reports_complications()** (5 connections) — `server/tests/unit/services/test_debrief_service.py`
- **test_no_pending_debrief_is_reported_and_nothing_changes()** (5 connections) — `server/tests/unit/services/test_debrief_service.py`
- **test_therapy_on_cooldown_is_explained_and_the_debrief_still_completes()** (5 connections) — `server/tests/unit/services/test_debrief_service.py`
- **FakeSession** (4 connections) — `server/tests/unit/services/test_debrief_service.py`
- **_commits()** (4 connections) — `server/tests/unit/services/test_debrief_service.py`
- **_pending()** (4 connections) — `server/tests/unit/services/test_debrief_service.py`
- **test_a_failing_recap_query_falls_back_to_the_general_overview()** (4 connections) — `server/tests/unit/services/test_debrief_service.py`
- **test_a_recap_with_no_records_falls_back_to_the_staff_note()** (4 connections) — `server/tests/unit/services/test_debrief_service.py`
- **test_a_therapy_failure_does_not_fail_the_debrief()** (4 connections) — `server/tests/unit/services/test_debrief_service.py`
- **test_therapy_runs_only_when_requested_and_reports_the_result()** (4 connections) — `server/tests/unit/services/test_debrief_service.py`
- **_adjustment()** (3 connections) — `server/tests/unit/services/test_debrief_service.py`
- **_player()** (3 connections) — `server/tests/unit/services/test_debrief_service.py`
- **.execute()** (2 connections) — `server/tests/unit/services/test_debrief_service.py`
- **.__init__()** (2 connections) — `server/tests/unit/services/test_debrief_service.py`
- **SimpleNamespace** (2 connections)
- **.rollback()** (1 connections) — `server/tests/unit/services/test_debrief_service.py`
- **fixture** (1 connections)
- **MonkeyPatch** (1 connections)
- **Unit tests for the debrief service: recap, optional therapy, and clearing…** (1 connections) — `server/tests/unit/services/test_debrief_service.py`
- **The recap session (faked) and the registry holding DEBRIEF_PENDING (real; built…** (1 connections) — `server/tests/unit/services/test_debrief_service.py`
- *... and 1 more nodes in this community*

## Relationships

- [test_scripted_actions.py](test_scripted_actions.py.md) (3 shared connections)
- [LucidityHarness](LucidityHarness.md) (2 shared connections)
- [lucidity_registry](lucidity_registry.md) (2 shared connections)
- [PlayerSnapshot](PlayerSnapshot.md) (2 shared connections)
- [test_lucidity_recovery_commands.py](test_lucidity_recovery_commands.py.md) (2 shared connections)
- [PlayerAggregate](PlayerAggregate.md) (2 shared connections)
- [ContainerService](ContainerService.md) (1 shared connections)
- [FakeDatabase](FakeDatabase.md) (1 shared connections)
- [models/lucidity.py](models-lucidity.py.md) (1 shared connections)
- [player_snapshot.py](player_snapshot.py.md) (1 shared connections)
- [test_active_lucidity_service.py](test_active_lucidity_service.py.md) (1 shared connections)
- [test_first_exposure.py](test_first_exposure.py.md) (1 shared connections)

## Source Files

- `server/tests/unit/services/test_debrief_service.py`

## Audit Trail

- EXTRACTED: 75 (96%)
- INFERRED: 3 (4%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*