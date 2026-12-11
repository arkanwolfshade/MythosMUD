"""Container and item-instance delegates for AsyncPersistenceLayer (ADR-029 step 9e-8: moved out of the facade)."""

# Stub-only attrs are provided by AsyncPersistenceLayer.__init__ at runtime.
# pyright: reportUninitializedInstanceVariable=false

from __future__ import annotations

import uuid
from datetime import datetime
from typing import Unpack, cast

from .async_persistence_constants import CreateItemInstanceInput, EnsureItemInstanceInput
from .async_persistence_types import ContainerCreateKwargs
from .persistence.container_create_params import ContainerCreateParams
from .persistence.repositories import ContainerRepository, ItemRepository


class AsyncPersistenceContainerFacade:
    """Mixin: container and item-instance methods, each a thin delegate to its repository."""

    _container_repo: ContainerRepository
    _item_repo: ItemRepository

    # Container methods
    async def create_container(
        self,
        source_type: str,
        params: ContainerCreateParams | None = None,
        **kwargs: Unpack[ContainerCreateKwargs],
    ) -> dict[str, object]:
        """
        Create a new container.

        Args:
            source_type: Type of container source (required)
            params: ContainerCreateParams object with all optional parameters (preferred)
            **kwargs: Individual parameters for backward compatibility

        Returns:
            dict: Container data dictionary
        """
        # Use params object if provided, otherwise create from kwargs
        if params is None:
            params = ContainerCreateParams(
                owner_id=kwargs.get("owner_id"),
                room_id=kwargs.get("room_id"),
                entity_id=kwargs.get("entity_id"),
                lock_state=kwargs.get("lock_state", "unlocked"),
                capacity_slots=kwargs.get("capacity_slots", 20),
                weight_limit=kwargs.get("weight_limit"),
                decay_at=kwargs.get("decay_at"),
                allowed_roles=kwargs.get("allowed_roles"),
                items_json=kwargs.get("items_json"),
                metadata_json=kwargs.get("metadata_json"),
            )

        return cast(dict[str, object], await self._container_repo.create_container(source_type, params))

    async def get_container(self, container_id: uuid.UUID) -> dict[str, object] | None:
        """Get a container by ID."""
        return cast(dict[str, object] | None, await self._container_repo.get_container(container_id))

    async def get_containers_by_room_id(self, room_id: str) -> list[dict[str, object]]:
        """Get all containers in a room."""
        return cast(list[dict[str, object]], await self._container_repo.get_containers_by_room_id(room_id))

    async def get_bank_container(self, owner_id: uuid.UUID) -> dict[str, object] | None:
        """Get a player's bank deposit box, or None if they have never opened one."""
        return await self._container_repo.get_bank_container(owner_id)

    async def get_containers_by_entity_id(self, entity_id: uuid.UUID) -> list[dict[str, object]]:
        """Get all containers owned by an entity."""
        return cast(list[dict[str, object]], await self._container_repo.get_containers_by_entity_id(entity_id))

    async def update_container(
        self,
        container_id: uuid.UUID,
        items_json: list[dict[str, object]] | None = None,
        lock_state: str | None = None,
        metadata_json: dict[str, object] | None = None,
        capacity_slots: int | None = None,
    ) -> dict[str, object] | None:
        """Update a container."""
        return cast(
            dict[str, object] | None,
            await self._container_repo.update_container(
                container_id, items_json, lock_state, metadata_json, capacity_slots
            ),
        )

    async def get_decayed_containers(self, current_time: datetime | None = None) -> list[dict[str, object]]:
        """Get decayed containers."""
        return cast(list[dict[str, object]], await self._container_repo.get_decayed_containers(current_time))

    async def delete_container(self, container_id: uuid.UUID) -> bool:
        """Delete a container."""
        return await self._container_repo.delete_container(container_id)

    # Item methods
    async def create_item_instance(
        self,
        item_instance_id: str,
        prototype_id: str,
        data: CreateItemInstanceInput | None = None,
    ) -> None:
        """Create a new item instance. Delegates to ItemRepository."""
        d = data or {}
        return await self._item_repo.create_item_instance(
            item_instance_id,
            prototype_id,
            d,
        )

    async def ensure_item_instance(
        self,
        item_instance_id: str,
        prototype_id: str,
        **kwargs: Unpack[EnsureItemInstanceInput],
    ) -> None:
        """
        Ensure an item instance exists. Delegates to ItemRepository.

        Accepts keyword arguments for owner_type, owner_id, quantity, metadata,
        origin_source, and origin_metadata to stay compatible with existing
        call sites while keeping the formal parameter count low for Lizard.
        """
        payload: EnsureItemInstanceInput = {
            "owner_type": kwargs.get("owner_type", "room"),
            "owner_id": kwargs.get("owner_id"),
            "quantity": kwargs.get("quantity", 1),
            "metadata": kwargs.get("metadata"),
            "origin_source": kwargs.get("origin_source"),
            "origin_metadata": kwargs.get("origin_metadata"),
        }

        return await self._item_repo.ensure_item_instance(item_instance_id, prototype_id, payload)

    async def item_instance_exists(self, item_instance_id: str) -> bool:
        """Check if an item instance exists. Delegates to ItemRepository."""
        return await self._item_repo.item_instance_exists(item_instance_id)
