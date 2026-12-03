"""Unit tests for the cleanse command handler (#804).

The command finds the character through the player registry and runs the rite as a corruption service call
(ADR-029 steps 5c and 9d-1a), so these tests run it on the registry harness and stand in only for the rite itself.
"""

from __future__ import annotations

import uuid
from datetime import UTC, datetime, timedelta
from types import SimpleNamespace
from unittest.mock import patch

import pytest

from server.commands.cleanse_command import handle_cleanse_command
from server.services.corruption_service import CorruptionActionOnCooldownError
from server.tests.fixtures.shared.player_registry import LucidityHarness, lucidity_registry

USER: dict[str, object] = {"username": "TestPlayer"}


class _Rite:
    """Stands in for CorruptionService: what the rite does, and when it may be tried again."""

    def __init__(self, *, on_cooldown_until: datetime | None = None, on_cooldown: bool = False) -> None:
        self.on_cooldown: bool = on_cooldown
        self.until: datetime | None = on_cooldown_until
        self.asked: list[tuple[uuid.UUID, str, str | None]] = []

    async def perform_recovery_action(
        self, player_id: uuid.UUID, *, action_code: str, location_id: str | None
    ) -> SimpleNamespace:
        self.asked.append((player_id, action_code, location_id))
        if self.on_cooldown:
            raise CorruptionActionOnCooldownError
        return SimpleNamespace(delta=-8, new_value=12)

    async def get_cooldown_expiry(self, player_id: uuid.UUID, action_code: str) -> datetime | None:
        _ = (player_id, action_code)
        return self.until


def _character() -> tuple[uuid.UUID, LucidityHarness]:
    """A registry with one character, whom the name lookup resolves to."""
    player_id = uuid.uuid4()
    harness = lucidity_registry({player_id: None}, row={"name": "TestPlayer", "current_room_id": "test_room"})
    harness.db.row = {"player_id": str(player_id)}
    return player_id, harness


async def _cleanse(harness: LucidityHarness, rite: _Rite) -> str:
    with (
        patch("server.commands.cleanse_command.player_registry", return_value=harness.registry),
        patch("server.commands.cleanse_command.CorruptionService", return_value=rite),
    ):
        result = await handle_cleanse_command({}, USER, None, None, "TestPlayer")
    return result["result"]


@pytest.mark.asyncio
async def test_a_name_the_registry_does_not_know_gets_the_identity_message() -> None:
    harness = lucidity_registry({})  # the name lookup finds no row

    assert "identity wavers" in await _cleanse(harness, _Rite())


@pytest.mark.asyncio
async def test_the_rite_runs_for_the_character_in_their_room_and_reports_the_change() -> None:
    player_id, harness = _character()
    rite = _Rite()

    text = await _cleanse(harness, rite)

    assert rite.asked == [(player_id, "cleanse", "test_room")]
    assert "cleansing rite" in text and "8" in text and "12/100" in text


@pytest.mark.asyncio
async def test_a_rite_on_cooldown_says_how_long_to_wait() -> None:
    _player_id, harness = _character()
    rite = _Rite(on_cooldown=True, on_cooldown_until=datetime.now(UTC) + timedelta(hours=3))

    assert "lingers in your blood" in await _cleanse(harness, rite)


@pytest.mark.asyncio
async def test_a_rite_on_cooldown_with_no_expiry_asks_for_patience() -> None:
    _player_id, harness = _character()

    assert "residue has not yet faded" in await _cleanse(harness, _Rite(on_cooldown=True))
