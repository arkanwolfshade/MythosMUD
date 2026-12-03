"""The /ground command finds both characters through the player registry (ADR-029 step 9d-1b).

The rescuer and the target are read by name when the ritual starts, and again when the channel elapses, to check that
they still share a room. These tests run it on a registry of named characters, with the lucidity service and the
channel timer faked.
"""

from __future__ import annotations

import asyncio
from collections.abc import Awaitable, Callable
from dataclasses import dataclass
from types import SimpleNamespace
from unittest.mock import AsyncMock, patch

import pytest

from server.commands.rescue_commands import handle_ground_command
from server.tests.unit.commands.ground_commands_test_support import (
    FakeConnectionManager,
    FakeLucidityService,
    NamedCharacters,
    RescueEventRecorder,
    ground_request,
)

USER: dict[str, object] = {"username": "TestPlayer"}


@dataclass
class _Rig:
    """The registry of named characters, and the fakes `handle_ground_command` resolves."""

    characters: NamedCharacters
    request: SimpleNamespace
    manager: FakeConnectionManager
    service: FakeLucidityService


def _rig(
    rooms: dict[str, str] | None = None,
    *,
    tier: str = "catatonic",
    apply_error: Exception | None = None,
    gone: bool = False,
) -> _Rig:
    manager = FakeConnectionManager()
    return _Rig(
        characters=NamedCharacters(rooms if rooms is not None else {"TestPlayer": "room_a", "OtherPlayer": "room_a"}),
        request=ground_request(manager),
        manager=manager,
        service=FakeLucidityService(error=apply_error, tier=tier, gone=gone),
    )


async def _run(
    rig: _Rig,
    command_data: dict[str, object] | None = None,
    *,
    after_start: Callable[[], Awaitable[None]] | None = None,
) -> tuple[dict[str, str], RescueEventRecorder]:
    """Run /ground with a short channel, call ``after_start`` once it is running, then wait for it to finish."""
    events = RescueEventRecorder()
    with (
        patch("server.commands.rescue_commands.player_registry", return_value=rig.characters.registry),
        patch("server.commands.rescue_commands.LucidityService", return_value=rig.service),
        patch("server.commands.ground_channel.ground_channel_seconds", return_value=0.05),
        patch("server.commands.rescue_commands.send_rescue_update_event", new=events),
    ):
        result = await handle_ground_command(
            {"target": "OtherPlayer"} if command_data is None else command_data, USER, rig.request, None, "TestPlayer"
        )
        if after_start is not None:
            await after_start()
        tasks = [c.task for c in rig.manager.grounding_channels.values() if c.task]
        _ = await asyncio.gather(*tasks)
    return result, events


@pytest.mark.asyncio
async def test_a_ground_without_a_target_asks_whom() -> None:
    result, _events = await _run(_rig(), {})

    assert "whom" in result["result"].lower()


@pytest.mark.asyncio
async def test_a_rescuer_the_registry_does_not_know_is_told_to_regain_their_bearings() -> None:
    result, _events = await _run(_rig({"OtherPlayer": "room_a"}))  # nobody is called TestPlayer

    assert "identity drifts" in result["result"].lower()


@pytest.mark.asyncio
async def test_a_target_the_registry_does_not_know_gets_no_echo() -> None:
    result, _events = await _run(_rig({"TestPlayer": "room_a"}))

    assert "echoes" in result["result"].lower()


@pytest.mark.asyncio
async def test_a_target_in_another_room_is_not_within_reach() -> None:
    rig = _rig({"TestPlayer": "room_a", "OtherPlayer": "room_b"})

    result, _events = await _run(rig)

    assert "not within reach" in result["result"].lower()
    assert rig.manager.grounding_channels == {}


@pytest.mark.asyncio
async def test_a_target_the_lucidity_ledger_cannot_find_cannot_be_grounded() -> None:
    rig = _rig(gone=True)

    result, _events = await _run(rig)

    assert "aura cannot be located" in result["result"].lower()
    assert rig.service.calls == []


@pytest.mark.asyncio
async def test_a_target_who_is_not_catatonic_needs_no_grounding() -> None:
    rig = _rig(tier="uneasy")

    result, _events = await _run(rig)

    assert "isn't catatonic" in result["result"].lower()
    assert rig.service.calls == []


@pytest.mark.asyncio
@pytest.mark.parametrize("key", ["target", "target_player"])
async def test_the_ritual_grounds_the_target_and_tells_both_participants(key: str) -> None:
    """ground starts a channel (channeling to both), then success events with role after the eta."""
    rig = _rig()

    result, events = await _run(rig, {key: "OtherPlayer"})

    assert "begin the grounding ritual" in result["result"]
    channeling = events.with_status("channeling")
    assert {e.role for e in channeling} == {"target", "rescuer"} and len(channeling) == 2
    assert all(e.eta_seconds == 0.05 for e in channeling)
    assert rig.service.calls == [(rig.characters.ids["OtherPlayer"], "ground_rescue")]
    assert {("success", "target"), ("success", "rescuer")} <= events.status_roles()
    assert rig.manager.grounding_channels == {} and rig.manager.grounding_by_rescuer == {}


@pytest.mark.asyncio
async def test_a_failing_adjustment_tells_both_participants_it_failed() -> None:
    rig = _rig(apply_error=Exception("Database error"))

    _result, events = await _run(rig)

    assert {("failed", "target"), ("failed", "rescuer")} <= events.status_roles()
    assert not events.with_status("success")


@pytest.mark.asyncio
async def test_a_target_who_leaves_the_room_during_the_channel_interrupts_the_ritual() -> None:
    """If the target is no longer in the rescuer's room when the channel elapses, no adjustment is applied."""
    rig = _rig()

    async def target_moves() -> None:
        await rig.characters.move("OtherPlayer", "room_b")

    result, events = await _run(rig, after_start=target_moves)

    assert "begin the grounding ritual" in result["result"]
    assert rig.service.calls == []
    assert not events.with_status("success") and not events.with_status("failed")
    assert {("interrupted", "target"), ("interrupted", "rescuer")} <= events.status_roles()


@pytest.mark.asyncio
async def test_the_ritual_cannot_start_during_combat() -> None:
    """The ritual cannot start during combat, mirroring /rest."""
    rig = _rig()
    with (
        patch("server.commands.rescue_commands.player_registry", return_value=rig.characters.registry),
        patch("server.commands.rescue_commands.LucidityService", return_value=rig.service),
        patch("server.commands.rescue_commands.check_player_in_combat", new=AsyncMock(return_value=True)),
    ):
        result = await handle_ground_command({"target": "OtherPlayer"}, USER, rig.request, None, "TestPlayer")

    assert "during combat" in result["result"]
    assert rig.manager.grounding_channels == {}
