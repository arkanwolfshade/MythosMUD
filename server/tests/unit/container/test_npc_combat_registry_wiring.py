"""Both places that build the NPC combat integration hand it the player registry (ADR-029 step 9c).

Without it the integration cannot tell a player from an NPC, and every NPC attack on a player would be refused, so the
wiring is worth pinning: the NPC bundle at container start, and the lifespan startup's own copy.
"""

from __future__ import annotations

from types import SimpleNamespace
from typing import cast
from unittest.mock import MagicMock, patch

import pytest
from fastapi import FastAPI

from server.app.lifespan_startup import (
    _create_npc_services_on_app,  # pyright: ignore[reportPrivateUsage]  # pylint: disable=protected-access  # Reason: TEST_DOUBLE - unit-testing the startup step that builds the NPC services  # Appropriate because: the lifespan needs the whole app, and this private step is where the integration is built
)
from server.container.bundles.npc import NPCBundle
from server.container.main import ApplicationContainer
from server.game.player_registry import PlayerRegistry
from server.tests.fixtures.shared.player_registry import FakeDatabase


class _Built(Exception):
    """Raised by the stand-in integration so the builder stops right after constructing it."""


def _container(registry: PlayerRegistry) -> ApplicationContainer:
    fake = SimpleNamespace(
        event_bus=MagicMock(), async_persistence=MagicMock(), persistence=MagicMock(), player_registry=registry
    )
    return cast(ApplicationContainer, cast(object, fake))


def _capture(captured: dict[str, object]) -> object:
    def construct(**kwargs: object) -> None:
        captured.update(kwargs)
        raise _Built

    return construct


@pytest.mark.asyncio
async def test_the_npc_bundle_gives_the_integration_the_registry() -> None:
    registry = PlayerRegistry(FakeDatabase().session)
    captured: dict[str, object] = {}

    with (
        patch("server.npc.combat_integration.NPCCombatIntegration", _capture(captured)),
        pytest.raises(_Built),
    ):
        await NPCBundle()._create_npc_services(_container(registry))  # pyright: ignore[reportPrivateUsage]  # pylint: disable=protected-access  # Reason: TEST_DOUBLE - unit-testing the bundle's private wiring step  # Appropriate because: initialize() needs the whole app, and this step is where the integration is built

    assert captured["player_registry"] is registry


def test_the_lifespan_startup_gives_its_integration_the_registry() -> None:
    registry = PlayerRegistry(FakeDatabase().session)
    captured: dict[str, object] = {}

    with (
        patch("server.npc.combat_integration.NPCCombatIntegration", _capture(captured)),
        pytest.raises(_Built),
    ):
        _create_npc_services_on_app(FastAPI(), _container(registry))

    assert captured["player_registry"] is registry
