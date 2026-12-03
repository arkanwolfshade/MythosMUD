"""Unit tests for skills command helpers."""

import uuid
from unittest.mock import MagicMock

import pytest

from server.commands import skills_commands as cmd
from server.game.skill_service import SkillService


def test_format_skills_output() -> None:
    skills = [{"skill_name": "Brawl", "value": 55}, {"skill_key": "dodge", "value": 30}]
    text = cmd._format_skills_output(skills)
    assert "Brawl: 55%" in text
    assert "dodge: 30%" in text


def test_resolve_player_id_from_string() -> None:
    pid = uuid.uuid4()
    player = MagicMock(player_id=str(pid))
    assert cmd._resolve_player_id(player) == pid


def test_resolve_user_id_from_dict() -> None:
    assert cmd._resolve_user_id({"id": "user-1"}, MagicMock()) == "user-1"


def test_get_container_services_missing() -> None:
    assert cmd._get_container_services(None) is None


def test_get_container_services_ok() -> None:
    request = MagicMock()
    request.app.state.container.async_persistence = MagicMock()
    request.app.state.container.skill_service = MagicMock(spec=SkillService)
    services = cmd._get_container_services(request)
    assert services is not None


@pytest.mark.asyncio
async def test_handle_skills_command_no_services() -> None:
    result = await cmd.handle_skills_command({}, {}, None, None, "Player")
    assert result["result"] == "Skills are not available."
