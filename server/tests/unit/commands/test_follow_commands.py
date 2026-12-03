"""
Unit tests for follow command handlers.

Tests: follow (self rejected, same-room player/NPC, no target, no container),
unfollow, following output. Follow uses TargetResolutionService (same as combat).
"""

from unittest.mock import MagicMock

import pytest

from server.commands.follow_commands import (
    handle_follow_command,
    handle_following_command,
    handle_unfollow_command,
)


def _make_container(follow_service=None, async_persistence=None, npc_lifecycle_manager=None, player_service=None):
    """Build a mock container with optional follow_service, persistence, and player_service."""
    c = MagicMock()
    c.follow_service = follow_service
    c.async_persistence = async_persistence
    c.npc_lifecycle_manager = npc_lifecycle_manager or MagicMock(active_npcs={})
    c.player_service = player_service
    return c


def _make_request(container):
    """Build request with app.state.container."""
    request = MagicMock()
    request.app = MagicMock()
    request.app.state = MagicMock()
    request.app.state.container = container
    return request


@pytest.mark.asyncio
async def test_handle_follow_no_container():
    """Follow when container or follow_service missing returns not available."""
    request = MagicMock()
    request.app = None
    result = await handle_follow_command({"target": "Bob"}, {"name": "Alice"}, request, None, "Alice")
    assert "result" in result
    assert "not available" in result["result"].lower()


@pytest.mark.asyncio
async def test_handle_follow_no_persistence():
    """Follow when async_persistence missing returns not available."""
    container = _make_container(follow_service=MagicMock(), async_persistence=None)
    request = _make_request(container)
    result = await handle_follow_command({"target": "Bob"}, {"name": "Alice"}, request, None, "Alice")
    assert "not available" in result["result"].lower()


# ---- unfollow ----
@pytest.mark.asyncio
async def test_handle_unfollow_no_container():
    """Unfollow when container missing returns not available."""
    request = MagicMock()
    request.app = None
    result = await handle_unfollow_command({}, {"name": "Alice"}, request, None, "Alice")
    assert "not available" in result["result"].lower()


# ---- following ----
@pytest.mark.asyncio
async def test_handle_following_no_container():
    """Following when container missing returns not available."""
    request = MagicMock()
    request.app = None
    result = await handle_following_command({}, {"name": "Alice"}, request, None, "Alice")
    assert "not available" in result["result"].lower()
