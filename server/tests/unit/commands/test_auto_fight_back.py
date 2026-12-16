"""``autofightback [yes|no]`` (#992)."""

import uuid
from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager
from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock, patch

import pytest

from server.commands.auto_fight_back import handle_auto_fight_back_command
from server.models.player import PlayerFlag
from server.utils.command_parser import parse_command

_MOD = "server.commands.auto_fight_back"


async def _run(action: str | None, stored: int) -> tuple[str, MagicMock]:
    """Run the command for a character whose stored flags are ``stored``; return its reply and the flag setter."""
    player_id = uuid.uuid4()
    set_flag: MagicMock = MagicMock()
    aggregate = SimpleNamespace(row=SimpleNamespace(set_player_flag=set_flag))

    @asynccontextmanager
    async def mutate(wanted: uuid.UUID) -> AsyncGenerator[SimpleNamespace]:
        assert wanted == player_id
        yield aggregate

    view = SimpleNamespace(row=SimpleNamespace(player_id=player_id, player_flags=stored))
    registry = SimpleNamespace(get_by_name=AsyncMock(return_value=view), mutate=mutate)
    command_data: dict[str, object] = {} if action is None else {"action": action}
    with patch(f"{_MOD}.player_registry", return_value=registry):
        out = await handle_auto_fight_back_command(command_data, {"username": "Armitage"}, None, None, "Armitage")
    return str(out["result"]), set_flag


@pytest.mark.asyncio
@pytest.mark.parametrize(("action", "on", "word"), [("yes", True, "is on"), ("no", False, "is off")])
async def test_setting_the_flag_persists_it(action: str, on: bool, word: str) -> None:
    text, set_flag = await _run(action, 0)
    assert word in text
    set_flag.assert_called_once_with(PlayerFlag.AUTO_FIGHT_BACK, on)


@pytest.mark.asyncio
async def test_no_argument_only_reports() -> None:
    text, set_flag = await _run(None, int(PlayerFlag.AUTO_FIGHT_BACK))
    assert "is on" in text
    set_flag.assert_not_called()


def test_parsing_accepts_yes_no_and_nothing() -> None:
    assert getattr(parse_command("autofightback yes"), "action", "?") == "yes"
    assert getattr(parse_command("autofightback"), "action", "?") is None
