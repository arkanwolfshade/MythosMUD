# .set_player_skills

> 54 nodes

## Key Concepts

- **SkillService** (27 connections) — `server/game/skill_service.py`
- **test_skill_service_graded.py** (16 connections) — `server/tests/unit/game/test_skill_service_graded.py`
- **.set_player_skills()** (10 connections) — `server/game/skill_service.py`
- **_service()** (10 connections) — `server/tests/unit/game/test_skill_service_graded.py`
- **Any** (9 connections)
- **UUID** (8 connections)
- **grade_d100()** (7 connections) — `server/game/skill_service.py`
- **._validate_occupation_slots()** (7 connections) — `server/game/skill_service.py`
- **._validate_personal_interest()** (7 connections) — `server/game/skill_service.py`
- **.validate_skills_payload()** (7 connections) — `server/game/skill_service.py`
- **.roll_best_skill_check()** (6 connections) — `server/game/skill_service.py`
- **._validate_no_overlap()** (6 connections) — `server/game/skill_service.py`
- **test_roll_skill_check_shares_the_graded_rule_a_roll_of_one_always_succeeds()** (6 connections) — `server/tests/unit/game/test_skill_service_graded.py`
- **asyncio** (6 connections)
- **._build_profession_mod_by_key()** (5 connections) — `server/game/skill_service.py`
- **._compute_final_skill_values()** (5 connections) — `server/game/skill_service.py`
- **.record_successful_skill_use()** (5 connections) — `server/game/skill_service.py`
- **.roll_skill_check()** (5 connections) — `server/game/skill_service.py`
- **test_best_skill_check_grades_the_roll_and_records_only_successes()** (5 connections) — `server/tests/unit/game/test_skill_service_graded.py`
- **.get_player_skills()** (4 connections) — `server/game/skill_service.py`
- **.get_skills_used_this_level()** (4 connections) — `server/game/skill_service.py`
- **.run_improvement_rolls()** (4 connections) — `server/game/skill_service.py`
- **test_best_skill_check_ignores_skills_that_were_not_asked_for()** (4 connections) — `server/tests/unit/game/test_skill_service_graded.py`
- **test_best_skill_check_uses_the_higher_of_the_two_skills()** (4 connections) — `server/tests/unit/game/test_skill_service_graded.py`
- **test_grade_d100()** (4 connections) — `server/tests/unit/game/test_skill_service_graded.py`
- *... and 29 more nodes in this community*

## Relationships

- [log_and_raise](log_and_raise.md) (8 shared connections)
- [SuccessLevel](SuccessLevel.md) (6 shared connections)
- [ValueError](ValueError.md) (5 shared connections)
- [lifespan_startup.py](lifespan_startup.py.md) (2 shared connections)
- [test_skill_service.py](test_skill_service.py.md) (2 shared connections)
- [server/models/__init__.py](server-models-__init__.py.md) (1 shared connections)

## Source Files

- `server/game/skill_service.py`
- `server/tests/unit/game/test_skill_service_graded.py`

## Audit Trail

- EXTRACTED: 111 (90%)
- INFERRED: 13 (10%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*