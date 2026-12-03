"""The /skills command finds the character through the player registry (ADR-029 step 9d-1a)."""

from __future__ import annotations

import uuid
from unittest.mock import AsyncMock, MagicMock, patch

import pytest

from server.commands import skills_commands as cmd
from server.game.skill_service import SkillService
from server.tests.fixtures.shared.player_registry import LucidityHarness, lucidity_registry


def _character(**row: object) -> tuple[uuid.UUID, LucidityHarness]:
    player_id = uuid.uuid4()
    harness = lucidity_registry({player_id: None}, row={"name": "Alice", "user_id": "user-1", **row})
    harness.db.row = {"player_id": str(player_id)}
    return player_id, harness


async def _skills(
    harness: LucidityHarness, current_user: dict[str, object], skill_service: SkillService
) -> tuple[str, AsyncMock]:
    get_skills = AsyncMock(return_value=[{"skill_name": "Brawl", "value": 40}])
    with (
        patch.object(skill_service, "get_player_skills", get_skills),
        patch.object(cmd, "_get_container_services", return_value=(MagicMock(), MagicMock(), skill_service)),
        patch.object(cmd, "player_registry", return_value=harness.registry),
        patch.object(cmd, "get_username_from_user", return_value="Alice"),
    ):
        result = await cmd.handle_skills_command({}, current_user, MagicMock(), None, "Alice")
    return result["result"], get_skills


@pytest.mark.asyncio
async def test_a_known_character_gets_their_skills() -> None:
    player_id, harness = _character()

    text, get_skills = await _skills(harness, {"id": "user-1"}, MagicMock(spec=SkillService))

    assert "Brawl: 40%" in text
    get_skills.assert_awaited_once_with(player_id, "user-1")


@pytest.mark.asyncio
async def test_the_characters_own_account_id_is_used_when_the_session_has_none() -> None:
    player_id, harness = _character(user_id="the-account")

    _text, get_skills = await _skills(harness, {}, MagicMock(spec=SkillService))

    get_skills.assert_awaited_once_with(player_id, "the-account")


@pytest.mark.asyncio
async def test_an_unknown_character_is_reported_and_no_skills_are_read() -> None:
    harness = lucidity_registry({})  # the name lookup finds nobody

    text, get_skills = await _skills(harness, {"id": "user-1"}, MagicMock(spec=SkillService))

    assert "Character not found" in text
    get_skills.assert_not_awaited()
