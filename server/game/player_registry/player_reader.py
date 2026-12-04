"""Players read through the player registry, as the detached ``Player`` snapshots the persistence layer returns.

ADR-029 step 9d-1c. ``AsyncPersistenceLayer.get_player_by_id``, ``get_player_by_name`` and ``get_players_batch`` hand
back the registry's copy of a player instead of the database row, which can trail the registry by one sweep for the lazy
parts (posture, XP, lucidity, ``last_active``). The snapshot is the same ``Player`` the repository builds from a row, so
the readers and their tests are unchanged. It is detached and nothing saves it: a player's rows are written only through
the registry (step 9a).

A registry unit of work cannot load a player it does not hold (``LockOrderError``). A reader that runs inside one asks
for a player nobody has loaded, so the database read it always had answers instead. This seam is transitional: step 9e
removes it together with the ORM ``Player``.
"""

from __future__ import annotations

import json
import uuid
from collections.abc import Awaitable, Callable, Mapping, Sequence
from typing import cast

from ...models.player import Player, PlayerInventory
from .aggregate import PlayerView
from .player_row import json_default
from .registry import LockOrderError, PlayerRegistry


def player_from_view(view: PlayerView) -> Player:
    """The ``Player`` the repository would build from the same row: a detached copy of what the registry holds."""
    row = view.row
    carried = json.dumps([dict(stack) for stack in view.inventory.carried], default=json_default)
    equipped = dict(view.inventory.equipped)
    player = Player(
        player_id=str(row.player_id),
        user_id=row.user_id,
        name=row.name,
        inventory=carried,
        current_room_id=row.current_room_id,
        respawn_room_id=row.respawn_room_id,
        experience_points=row.experience_points,
        level=row.level,
        is_admin=int(row.is_admin),
        profession_id=row.profession_id or 0,
        created_at=row.created_at,
        last_active=row.last_active,
        stats=dict(row.stats),
        is_deleted=row.is_deleted,
        deleted_at=row.deleted_at,
        tutorial_instance_id=row.tutorial_instance_id,
    )
    player.inventory_record = PlayerInventory(
        player_id=str(row.player_id),
        inventory_json=carried,
        equipped_json=json.dumps(equipped, default=json_default),
    )
    player.set_equipped_items(
        {slot: cast(Mapping[str, object], stack) for slot, stack in equipped.items() if isinstance(stack, Mapping)}
    )
    return player


def _as_uuid(player_id: object) -> uuid.UUID | None:
    """The id as a UUID, or None if it is not one.

    Callers pass the ORM ``Player.player_id`` (a string) though the layer is typed for UUIDs, and the repository
    tolerated it. The registry keys its entries by UUID, so a string would load a second, never-updated copy.
    """
    if isinstance(player_id, uuid.UUID):
        return player_id
    try:
        return uuid.UUID(str(player_id))
    except ValueError:
        return None


class RegistryPlayerReader:
    """Answers the persistence layer's by-id, by-name and batch reads from the player registry.

    Each method takes ``otherwise``: the repository read to use when the registry cannot answer (the caller is inside
    a unit of work that does not hold the player), or, for a batch, for the players that are not loaded.
    """

    _registry: PlayerRegistry

    def __init__(self, registry: PlayerRegistry) -> None:
        self._registry = registry

    async def by_id(
        self, player_id: uuid.UUID | str, otherwise: Callable[[uuid.UUID], Awaitable[Player | None]]
    ) -> Player | None:
        """The player with this id, as a UUID or its string form (deleted ones included), or None."""
        key = _as_uuid(player_id)
        if key is None:
            return None  # not an id any player has
        try:
            view = await self._registry.get(key)
        except LockOrderError:
            return await otherwise(key)
        return player_from_view(view) if view is not None else None

    def fresh(self, players: Sequence[Player]) -> list[Player]:
        """``players`` (rows just read), with the registry's copy in place of each one it holds.

        A held player's lazy columns (``last_active``, the tutorial marker) can be newer than the row. No queries, and
        nobody is loaded: only players already in the registry are swapped.
        """
        copies: list[Player] = []
        for player in players:
            key = _as_uuid(player.player_id)
            view = self._registry.peek(key) if key is not None else None
            copies.append(player_from_view(view) if view is not None else player)
        return copies

    async def by_name(self, name: str, otherwise: Callable[[str], Awaitable[Player | None]]) -> Player | None:
        """The active character called ``name`` (any case), or None."""
        try:
            view = await self._registry.get_by_name(name)
        except LockOrderError:
            return await otherwise(name)
        return player_from_view(view) if view is not None else None

    async def many(
        self, player_ids: Sequence[uuid.UUID], otherwise: Callable[[list[uuid.UUID]], Awaitable[list[Player]]]
    ) -> dict[uuid.UUID, Player]:
        """The players that exist among ``player_ids``, by id.

        Loaded players come from the registry. Loading one costs several queries, so everyone else is read with the
        repository's single batch query instead of being loaded (and held for the idle TTL) one by one.
        """
        found: dict[uuid.UUID, Player] = {}
        unloaded: list[uuid.UUID] = []
        for player_id in player_ids:
            key = _as_uuid(player_id)
            view = self._registry.peek(key) if key is not None else None
            if view is None:
                unloaded.append(player_id)
            else:
                found[player_id] = player_from_view(view)
        if unloaded:
            for player in await otherwise(unloaded):
                found[uuid.UUID(str(player.player_id))] = player
        return found
