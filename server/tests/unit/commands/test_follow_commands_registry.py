"""The follow commands find the caller through the player registry (ADR-029 step 9d-1b).

``/follow`` resolves its target with the target-resolution service and asks the follow service to act; ``/unfollow``
and ``/following`` read the caller's id. All three identify the caller by name, so these tests run them on a registry
of one character and fake the services around it.
"""

from __future__ import annotations

import uuid
from types import SimpleNamespace
from unittest.mock import patch

import pytest

from server.commands.follow_commands import (
    handle_follow_command,
    handle_following_command,
    handle_unfollow_command,
)
from server.schemas.shared import TargetMatch, TargetResolutionResult
from server.schemas.shared import TargetType as SchemaTargetType
from server.tests.fixtures.shared.player_registry import LucidityHarness, lucidity_registry

USER: dict[str, object] = {"name": "Alice"}


class _FollowService:
    """Records what the commands ask of the follow service."""

    def __init__(self, unfollow_reply: str = "You are no longer following anyone.") -> None:
        self.follow_requests: list[tuple[object, ...]] = []
        self.follow_kwargs: list[dict[str, object]] = []
        self.unfollowed: list[object] = []
        self.displayed: list[object] = []
        self._unfollow_reply: str = unfollow_reply

    async def request_follow(self, *args: object, **kwargs: object) -> dict[str, object]:
        self.follow_requests.append(args)
        self.follow_kwargs.append(kwargs)
        return {"success": True, "result": "Follow request sent."}

    def unfollow(self, player_id: object) -> dict[str, object]:
        self.unfollowed.append(player_id)
        return {"success": True, "result": self._unfollow_reply}

    async def get_following_display(self, player_id: object, persistence: object) -> str:
        _ = persistence
        self.displayed.append(player_id)
        return "You are not following anyone."


class _Resolver:
    """Stands in for TargetResolutionService."""

    def __init__(self, outcome: TargetResolutionResult) -> None:
        self._outcome: TargetResolutionResult = outcome

    async def resolve_target(self, requestor_id: str, identifier: str) -> TargetResolutionResult:
        _ = (requestor_id, identifier)
        return self._outcome


def _said(result: dict[str, object]) -> str:
    """The reply a command gave, lower-cased for matching."""
    return str(result["result"]).lower()


def _alice(known: bool = True) -> tuple[uuid.UUID, LucidityHarness]:
    """A registry where the name lookup finds Alice (or nobody)."""
    player_id = uuid.uuid4()
    harness = lucidity_registry({player_id: None} if known else {}, row={"name": "Alice"})
    harness.db.row = {"player_id": str(player_id)} if known else None
    return player_id, harness


def _request(follow_service: _FollowService | None) -> SimpleNamespace:
    container = SimpleNamespace(
        follow_service=follow_service,
        async_persistence=SimpleNamespace(),
        player_service=SimpleNamespace(),
    )
    return SimpleNamespace(app=SimpleNamespace(state=SimpleNamespace(container=container)))


def _found(target_id: str, name: str, kind: SchemaTargetType) -> TargetResolutionResult:
    match = TargetMatch(target_id=target_id, target_name=name, target_type=kind, room_id="room_1")
    return TargetResolutionResult(success=True, matches=[match], search_term=name, room_id="room_1")


async def _follow(
    harness: LucidityHarness, follow_service: _FollowService, outcome: TargetResolutionResult, target: str
) -> dict[str, object]:
    with (
        patch("server.commands.follow_commands.player_registry", return_value=harness.registry),
        patch("server.commands.follow_commands.TargetResolutionService", return_value=_Resolver(outcome)),
    ):
        return await handle_follow_command({"target": target}, USER, _request(follow_service), None, "Alice")


@pytest.mark.asyncio
async def test_a_follower_the_registry_does_not_know_is_not_in_the_game() -> None:
    _player_id, harness = _alice(known=False)
    service = _FollowService()

    with patch("server.commands.follow_commands.player_registry", return_value=harness.registry):
        result = await handle_follow_command({"target": "Bob"}, USER, _request(service), None, "Alice")

    assert "not in the game" in _said(result)
    assert service.follow_requests == []


@pytest.mark.asyncio
async def test_following_a_player_asks_the_follow_service_with_the_callers_id_and_name() -> None:
    player_id, harness = _alice()
    service = _FollowService()
    other_id = str(uuid.uuid4())

    result = await _follow(harness, service, _found(other_id, "Bob", SchemaTargetType.PLAYER), "Bob")

    assert result["result"] == "Follow request sent."
    assert service.follow_requests == [(str(player_id), other_id, "player", "Alice")]
    assert service.follow_kwargs == [{"target_display_name": "Bob"}]


@pytest.mark.asyncio
async def test_following_an_npc_is_asked_as_an_npc() -> None:
    _player_id, harness = _alice()
    service = _FollowService()

    _ = await _follow(harness, service, _found("npc_guard_1", "Guard", SchemaTargetType.NPC), "Guard")

    assert service.follow_requests[0][2] == "npc"
    assert service.follow_kwargs == [{"target_display_name": "Guard"}]


@pytest.mark.asyncio
async def test_a_target_that_is_not_here_is_reported_and_no_request_is_made() -> None:
    _player_id, harness = _alice()
    service = _FollowService()
    nobody = TargetResolutionResult(
        success=False,
        error_message="No targets found matching 'NobodyHere'",
        search_term="NobodyHere",
        room_id="room_1",
    )

    result = await _follow(harness, service, nobody, "NobodyHere")

    assert "no targets found" in str(result["result"]).lower()
    assert service.follow_requests == []


@pytest.mark.asyncio
async def test_following_with_no_target_shows_the_usage_line() -> None:
    _player_id, harness = _alice()
    service = _FollowService()

    with patch("server.commands.follow_commands.player_registry", return_value=harness.registry):
        result = await handle_follow_command({}, USER, _request(service), None, "Alice")

    assert "follow who" in _said(result)
    assert service.follow_requests == []


@pytest.mark.asyncio
@pytest.mark.parametrize("reply", ["You are no longer following anyone.", "You weren't following anyone."])
async def test_unfollow_passes_the_callers_id_and_returns_the_services_answer(reply: str) -> None:
    player_id, harness = _alice()
    service = _FollowService(unfollow_reply=reply)

    with patch("server.commands.follow_commands.player_registry", return_value=harness.registry):
        result = await handle_unfollow_command({}, USER, _request(service), None, "Alice")

    assert result["result"] == reply
    assert service.unfollowed == [str(player_id)]


@pytest.mark.asyncio
async def test_unfollow_by_a_character_the_registry_does_not_know_is_not_in_the_game() -> None:
    _player_id, harness = _alice(known=False)
    service = _FollowService()

    with patch("server.commands.follow_commands.player_registry", return_value=harness.registry):
        result = await handle_unfollow_command({}, USER, _request(service), None, "Alice")

    assert "not in the game" in _said(result)
    assert service.unfollowed == []


@pytest.mark.asyncio
async def test_following_shows_who_follows_whom_for_the_callers_id() -> None:
    player_id, harness = _alice()
    service = _FollowService()

    with patch("server.commands.follow_commands.player_registry", return_value=harness.registry):
        result = await handle_following_command({}, USER, _request(service), None, "Alice")

    assert result["result"] == "You are not following anyone."
    assert service.displayed == [str(player_id)]
