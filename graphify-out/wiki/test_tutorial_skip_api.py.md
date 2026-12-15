# test_tutorial_skip_api.py

> 19 nodes

## Key Concepts

- **test_tutorial_skip_api.py** (17 connections) — `server/tests/unit/api/test_tutorial_skip_api.py`
- **tutorial_skip_eligibility()** (14 connections) — `server/api/tutorial_skip.py`
- **_create()** (8 connections) — `server/tests/unit/api/test_tutorial_skip_api.py`
- **_user()** (7 connections) — `server/tests/unit/api/test_tutorial_skip_api.py`
- **test_an_account_that_never_finished_the_tutorial_cannot_skip_it()** (6 connections) — `server/tests/unit/api/test_tutorial_skip_api.py`
- **_created()** (5 connections) — `server/tests/unit/api/test_tutorial_skip_api.py`
- **test_a_character_that_takes_the_tutorial_is_not_checked_or_skipped()** (5 connections) — `server/tests/unit/api/test_tutorial_skip_api.py`
- **test_an_eligible_skip_starts_in_the_ward_with_the_finished_end_state()** (5 connections) — `server/tests/unit/api/test_tutorial_skip_api.py`
- **test_the_eligibility_endpoint_reports_whether_the_account_may_skip()** (4 connections) — `server/tests/unit/api/test_tutorial_skip_api.py`
- **asyncio** (4 connections)
- **_request()** (2 connections) — `server/tests/unit/api/test_tutorial_skip_api.py`
- **Depends** (1 connections)
- **get** (1 connections)
- **get_current_user** (1 connections)
- **get_quest_service** (1 connections)
- **TutorialSkipEligibilityResponse** (1 connections)
- **Whether a new character may skip the First Exposure tutorial (the client shows…** (1 connections) — `server/api/tutorial_skip.py`
- **Skipping First Exposure at creation is server-verified (#1081): the eligibility…** (1 connections) — `server/tests/unit/api/test_tutorial_skip_api.py`
- **start_in_tutorial=false used to be trusted; now the server refuses it and…** (1 connections) — `server/tests/unit/api/test_tutorial_skip_api.py`

## Relationships

- [LoggedHTTPException](LoggedHTTPException.md) (8 shared connections)
- [server/dependencies.py](server-dependencies.py.md) (4 shared connections)
- [AsyncPersistenceLayer](AsyncPersistenceLayer.md) (1 shared connections)
- [QuestService](QuestService.md) (1 shared connections)
- [player_snapshot.py](player_snapshot.py.md) (1 shared connections)
- [DatabaseError](DatabaseError.md) (1 shared connections)
- [models/user.py](models-user.py.md) (1 shared connections)

## Source Files

- `server/api/tutorial_skip.py`
- `server/tests/unit/api/test_tutorial_skip_api.py`

## Audit Trail

- EXTRACTED: 49 (96%)
- INFERRED: 2 (4%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*