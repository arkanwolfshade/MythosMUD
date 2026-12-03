"""
Unit tests for exploration command handlers.

The explore command checks that the named character exists, through the player registry (ADR-029 step 9d-1a).
"""

import uuid
from unittest.mock import patch

import pytest

from server.commands.exploration_commands import handle_explore_command
from server.tests.fixtures.shared.player_registry import LucidityHarness, lucidity_registry


def _registry_knowing(name: str | None) -> LucidityHarness:
    """A registry where the name lookup finds one character, or nobody for ``None``."""
    player_id = uuid.uuid4()
    harness = lucidity_registry({player_id: None} if name else {}, row={"name": name or ""})
    harness.db.row = {"player_id": str(player_id)} if name else None
    return harness


@pytest.mark.asyncio
async def test_handle_explore_command_names_the_character_and_explores() -> None:
    harness = _registry_knowing("TestPlayer")

    with patch("server.commands.exploration_commands.player_registry", return_value=harness.registry):
        result = await handle_explore_command({}, {"name": "TestPlayer"}, None, None, "TestPlayer")

    assert result == {"result": "TestPlayer explores the surrounding area."}


@pytest.mark.asyncio
async def test_handle_explore_command_for_an_unknown_character_is_an_error() -> None:
    harness = _registry_knowing(None)

    with patch("server.commands.exploration_commands.player_registry", return_value=harness.registry):
        result = await handle_explore_command({"name": "Nobody"}, {}, None, None, "TestPlayer")

    assert "not found" in result["result"].lower()


@pytest.mark.asyncio
async def test_the_target_defaults_to_the_calling_player() -> None:
    harness = _registry_knowing("TestPlayer")

    with patch("server.commands.exploration_commands.player_registry", return_value=harness.registry):
        result = await handle_explore_command({}, {}, None, None, "TestPlayer")

    assert result["result"].startswith("TestPlayer explores")
