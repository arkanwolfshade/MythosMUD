"""The container-backed player registry accessor (ADR-029 step 9b), which readers outside the container use."""

from __future__ import annotations

from types import SimpleNamespace

import pytest

from server.container.async_persistence_access import get_container_player_registry
from server.container.main import ApplicationContainer
from server.game.player_registry import PlayerRegistry
from server.tests.fixtures.shared.player_registry import FakeDatabase


def _container_with(registry: PlayerRegistry | None, monkeypatch: pytest.MonkeyPatch) -> None:
    """Make ``ApplicationContainer.get_instance()`` answer with a container holding ``registry``."""
    monkeypatch.setattr(ApplicationContainer, "get_instance", lambda: SimpleNamespace(player_registry=registry))


def test_the_accessor_returns_the_containers_registry(monkeypatch: pytest.MonkeyPatch) -> None:
    registry = PlayerRegistry(FakeDatabase().session)
    _container_with(registry, monkeypatch)

    assert get_container_player_registry() is registry


def test_the_accessor_refuses_when_the_container_has_no_registry(monkeypatch: pytest.MonkeyPatch) -> None:
    _container_with(None, monkeypatch)

    with pytest.raises(RuntimeError, match="PlayerRegistry not initialized"):
        _ = get_container_player_registry()
