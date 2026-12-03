"""Access the DI container's live AsyncPersistenceLayer and PlayerRegistry singletons."""

from __future__ import annotations

import importlib
from typing import TYPE_CHECKING, Protocol, cast

if TYPE_CHECKING:
    from server.async_persistence import AsyncPersistenceLayer
    from server.game.player_registry import PlayerRegistry


class _ContainerWithPersistence(Protocol):  # pylint: disable=too-few-public-methods  # Reason: Protocol stub
    """Container singleton surface needed for persistence lookup."""

    async_persistence: AsyncPersistenceLayer | None
    player_registry: PlayerRegistry | None


class _ApplicationContainerType(Protocol):  # pylint: disable=too-few-public-methods  # Reason: Protocol stub
    """ApplicationContainer.get_instance without importing container.main."""

    @staticmethod
    def get_instance() -> _ContainerWithPersistence: ...  # pylint: disable=missing-function-docstring  # Reason: Protocol stub


def get_container_async_persistence() -> AsyncPersistenceLayer:
    """
    Return the container-backed AsyncPersistenceLayer instance.

    Uses importlib for ApplicationContainer so this module does not statically
    import container.main (basedpyright import cycle through combat/DI bundles).
    """
    loaded = importlib.import_module("server.container.main")
    app_container = cast(_ApplicationContainerType, loaded.ApplicationContainer)
    container = app_container.get_instance()
    if container.async_persistence is None:
        raise RuntimeError("AsyncPersistenceLayer not initialized in container")
    return container.async_persistence


def get_container_player_registry() -> PlayerRegistry:
    """Return the container-backed PlayerRegistry, loaded the same way as the persistence layer above."""
    loaded = importlib.import_module("server.container.main")
    app_container = cast(_ApplicationContainerType, loaded.ApplicationContainer)
    registry = app_container.get_instance().player_registry
    if registry is None:
        raise RuntimeError("PlayerRegistry not initialized in container")
    return registry
