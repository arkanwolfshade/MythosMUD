"""Dodge base of DEX / 2 and single-skill rolls (#992)."""

import uuid
from types import SimpleNamespace
from typing import cast
from unittest.mock import AsyncMock, MagicMock, patch

import pytest

from server.game.skill_service import SkillService, SuccessLevel
from server.models.skill import Skill

_RANDINT = "server.game.skill_service.random.randint"


def _service(rows: list[SimpleNamespace] | None = None) -> tuple[SkillService, MagicMock]:
    player_skills = MagicMock()
    player_skills.get_by_player_id = AsyncMock(return_value=rows or [])
    player_skills.delete_for_player = AsyncMock()
    player_skills.insert_many = AsyncMock()
    persistence = MagicMock()
    persistence.get_player_by_id = AsyncMock(return_value=SimpleNamespace(level=3))
    use_log = MagicMock()
    use_log.record_use = AsyncMock()
    return SkillService(MagicMock(), player_skills, use_log, persistence), player_skills


def _skill(skill_id: int, key: str, base: int) -> Skill:
    return cast(Skill, cast(object, SimpleNamespace(id=skill_id, key=key, base_value=base)))


@pytest.mark.parametrize(
    ("slots", "personal", "expected"),
    [
        ([], [], 30),  # unslotted: DEX / 2
        ([], [{"skill_id": 1}], 50),  # personal interest: DEX / 2 + 20
        ([{"skill_id": 1, "value": 70}], [], 70),  # occupation slot: the slot value
    ],
)
def test_dodge_base_is_half_dexterity(
    slots: list[dict[str, int]], personal: list[dict[str, int]], expected: int
) -> None:
    dodge = _skill(1, "dodge", 0)
    service, _ = _service()
    # pylint: disable=protected-access  # Reason: the pure value computation is the seam under test
    final = service._compute_final_skill_values(  # pyright: ignore[reportPrivateUsage]
        [dodge], {1: dodge}, {"dodge": dodge}, {}, slots, personal, stats_for_edu=50, stats_for_dex=61
    )
    assert final[1] == expected


@pytest.mark.asyncio
async def test_roll_skill_by_key_grades_the_stored_value_and_records_use() -> None:
    row = SimpleNamespace(skill_id=7, value=60, skill=SimpleNamespace(key="dodge"))
    service, _ = _service([row])
    service.record_successful_skill_use = AsyncMock()
    with patch(_RANDINT, return_value=20):
        assert await service.roll_skill_by_key(uuid.uuid4(), "dodge", 0) is SuccessLevel.HARD
    service.record_successful_skill_use.assert_awaited_once()


@pytest.mark.asyncio
async def test_roll_skill_by_key_uses_the_fallback_without_recording() -> None:
    service, _ = _service([])
    service.record_successful_skill_use = AsyncMock()
    with patch(_RANDINT, return_value=20):
        assert await service.roll_skill_by_key(uuid.uuid4(), "fighting", 25) is SuccessLevel.REGULAR
    service.record_successful_skill_use.assert_not_awaited()
