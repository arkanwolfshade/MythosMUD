"""
Async persistence layer for MythosMUD.

This module provides an async version of the persistence layer using SQLAlchemy ORM
for true async PostgreSQL database operations without blocking the event loop.

This is now a facade that delegates to focused async repositories.
"""

# Facade exposes RoomCacheLoader._* helpers via async_persistence_room_facade (unit tests).

# pylint: disable=too-many-public-methods
# Reason: Facade legitimately exposes many public methods; helpers live in
# async_persistence_room_loader, async_persistence_constants, async_persistence_direct_queries,
# async_persistence_types, and async_persistence_room_facade.

from __future__ import annotations

import asyncio
import uuid
from collections.abc import Awaitable, Callable, Sequence
from datetime import UTC, datetime
from typing import TYPE_CHECKING, Unpack, cast

from structlog.stdlib import BoundLogger

from .async_persistence_constants import (
    PROFESSION_COLUMNS,
    CreateItemInstanceInput,
    EnsureItemInstanceInput,
)
from .async_persistence_direct_queries import fetch_professions, fetch_user_by_username_case_insensitive
from .async_persistence_room_facade import AsyncPersistenceRoomFacade
from .async_persistence_room_loader import RoomCacheLoader
from .async_persistence_types import (
    ContainerCreateKwargs,
    CorruptionAdjustOptions,
    InstanceRoomLookup,
    PlayerEffectOptions,
    PlayerEffectsWriting,
)
from .events import EventBus
from .models.player import Player
from .models.player_data import PlayerData
from .models.profession import Profession
from .models.user import User
from .persistence.container_create_params import ContainerCreateParams
from .persistence.protocols import PlayerRepositoryProtocol, RoomRepositoryProtocol
from .persistence.repositories import (
    ContainerRepository,
    ItemRepository,
    PlayerEffectRepository,
    PlayerRepository,
    ProfessionRepository,
    RoomRepository,
)
from .structured_logging.enhanced_logging_config import get_logger

if TYPE_CHECKING:
    from .game.player_registry.player_reader import RegistryPlayerReader
    from .models.corruption import CorruptionAdjusting, CorruptionUpdateResult
    from .models.player_dp import DpAdjusting
    from .models.room import Room

# (player_id, delta, reason_code): apply one lucidity adjustment and commit it.
LucidityAdjuster = Callable[[uuid.UUID, int, str], Awaitable[None]]
# (player_id, stats key, delta, reason): add delta to one numeric stats key and commit it (ADR-029 step 8c).
StatAdjuster = Callable[[uuid.UUID, str, int, str], Awaitable[None]]
# (player_id, when): record the player's activity as a registry unit (ADR-029 step 8c-ii).
LastActiveToucher = Callable[[uuid.UUID, datetime], Awaitable[None]]
# Reads a player's LCD from the player registry (ADR-029 step 5b-i).
LucidityReader = Callable[[uuid.UUID], Awaitable[int]]

logger = get_logger(__name__)

__all__ = [
    "AsyncPersistenceLayer",
    "PROFESSION_COLUMNS",
]


class AsyncPersistenceLayer(AsyncPersistenceRoomFacade):  # pylint: disable=too-many-instance-attributes  # Reason: Persistence layer requires multiple repository instances and caches
    """Async persistence layer: async PostgreSQL operations (SQLAlchemy async sessions) that never block the loop."""

    _event_bus: EventBus | None
    _logger: BoundLogger
    _room_cache: dict[str, Room]
    _room_mappings: dict[str, object]
    _room_cache_loaded: bool
    _room_cache_loading: asyncio.Lock | None
    _room_repo: RoomRepositoryProtocol
    _player_repo: PlayerRepositoryProtocol
    _profession_repo: ProfessionRepository
    _stat_adjuster: StatAdjuster | None
    _player_reader: RegistryPlayerReader | None
    _last_active_toucher: LastActiveToucher | None
    _health_service: DpAdjusting | None
    _effects_service: PlayerEffectsWriting | None
    _container_repo: ContainerRepository
    _item_repo: ItemRepository
    _player_effect_repo: PlayerEffectRepository
    _instance_manager: InstanceRoomLookup | None
    _lucidity_adjuster: LucidityAdjuster | None
    _lucidity_reader: LucidityReader | None
    _corruption_service: CorruptionAdjusting | None
    _room_loader: RoomCacheLoader

    def __init__(
        self,
        _db_path: str | None = None,
        _log_path: str | None = None,
        event_bus: EventBus | None = None,
        _skip_room_cache: bool = False,
    ) -> None:
        """Initialize the async persistence layer: a facade over focused async repositories.

        Args:
            _db_path: Deprecated - kept for backward compatibility only (SQLAlchemy manages the connection)
            _log_path: Deprecated - kept for backward compatibility only (enhanced_logging_config logs)
            event_bus: Optional event bus for publishing events
            _skip_room_cache: Deprecated - the room cache loads lazily (warmup_room_cache() or first access)
        """
        self._event_bus = event_bus
        self._logger = get_logger(__name__)
        self._room_cache = {}
        self._room_mappings = {}
        self._room_cache_loaded = False
        self._room_cache_loading = None  # Will be created on first async access

        # Initialize repositories (facade pattern). Typed to protocols for dependency inversion (ADR-005).
        self._room_repo = RoomRepository(self._room_cache)
        self._player_repo = PlayerRepository(self._room_cache, event_bus)
        self._profession_repo = ProfessionRepository()
        self._stat_adjuster = None
        self._last_active_toucher = None
        self._player_reader = None
        self._health_service = None
        self._effects_service = None
        self._container_repo = ContainerRepository()
        self._item_repo = ItemRepository()
        self._player_effect_repo = PlayerEffectRepository()
        self._instance_manager = None
        self._lucidity_adjuster = None
        self._lucidity_reader = None
        self._corruption_service = None
        self._room_loader = RoomCacheLoader(self._room_cache, self._room_mappings, self._logger, event_bus)

    def set_instance_manager(self, instance_manager: InstanceRoomLookup) -> None:
        """Set the instance manager for instanced room lookup (instance-first)."""
        self._instance_manager = instance_manager

    def set_lucidity_adjuster(self, adjuster: LucidityAdjuster | None) -> None:
        """Set how lucidity changes here are applied (LucidityService); injected by the combat bundle, not imported."""
        self._lucidity_adjuster = adjuster

    def set_lucidity_reader(self, reader: LucidityReader | None) -> None:
        """Set how this layer reads a player's LCD: from the player registry. Injected like the adjuster."""
        self._lucidity_reader = reader

    def set_corruption_service(self, service: CorruptionAdjusting | None) -> None:
        """Set the CorruptionService (on the player registry) ``adjust_corruption`` runs; injected like the adjuster."""
        self._corruption_service = service

    def set_health_service(self, service: DpAdjusting | None) -> None:
        """Set the PlayerHealthService (on the player registry) that damage and healing run; injected likewise."""
        self._health_service = service

    def set_player_reader(self, reader: RegistryPlayerReader | None) -> None:
        """Set where by-id, by-name and batch player reads come from: the player registry (ADR-029 step 9d-1c)."""
        self._player_reader = reader

    def set_stat_adjuster(self, adjuster: StatAdjuster | None) -> None:
        """Set how fear and occult knowledge change (a player registry unit); injected like the lucidity adjuster."""
        self._stat_adjuster = adjuster

    def set_last_active_toucher(self, toucher: LastActiveToucher | None) -> None:
        """Set how ``last_active`` is recorded (a player registry unit); injected like the stat adjuster."""
        self._last_active_toucher = toucher

    def set_effects_service(self, service: PlayerEffectsWriting | None) -> None:
        """Set the PlayerEffects (on the player registry) that adding and removing effects run; injected likewise."""
        self._effects_service = service

    async def close(self) -> None:
        """Close and cleanup resources.

        Note: SQLAlchemy async sessions are managed by the session context manager,
        so no explicit cleanup is needed here. This method is kept for backward compatibility.
        """
        self._logger.debug("AsyncPersistenceLayer.close() called - no cleanup needed (sessions managed by context)")

    async def get_player_by_name(self, name: str) -> Player | None:
        """Get a player by name: the player registry's copy once wired, else PlayerRepository's."""
        if self._player_reader is not None:
            return await self._player_reader.by_name(name, self._player_repo.get_player_by_name)
        await self._ensure_room_cache_loaded()  # validate_and_fix_player_room checks the cache
        return await self._player_repo.get_player_by_name(name)

    async def get_player_by_id(self, player_id: uuid.UUID) -> Player | None:
        """Get a player by ID: the player registry's copy once wired, else PlayerRepository's."""
        if self._player_reader is not None:
            return await self._player_reader.by_id(player_id, self._player_repo.get_player_by_id)
        await self._ensure_room_cache_loaded()  # validate_and_fix_player_room checks the cache
        return await self._player_repo.get_player_by_id(player_id)

    def _fresh(self, players: list[Player]) -> list[Player]:
        return self._player_reader.fresh(players) if self._player_reader is not None else players

    async def get_players_by_user_id(self, user_id: str) -> list[Player]:
        """Get all players (including deleted) for a user ID. Delegates to PlayerRepository."""
        await self._ensure_room_cache_loaded()  # validate_and_fix_player_room checks the cache
        return self._fresh(await self._player_repo.get_players_by_user_id(user_id))

    async def get_active_players_by_user_id(self, user_id: str) -> list[Player]:
        """Get active (non-deleted) players for a user ID. Delegates to PlayerRepository."""
        await self._ensure_room_cache_loaded()  # validate_and_fix_player_room checks the cache
        return self._fresh(await self._player_repo.get_active_players_by_user_id(user_id))

    async def get_player_by_user_id(self, user_id: str) -> Player | None:
        """Get the first active player by user ID (backward compatibility). Delegates to PlayerRepository."""
        await self._ensure_room_cache_loaded()  # validate_and_fix_player_room checks the cache
        player = await self._player_repo.get_player_by_user_id(user_id)
        return self._fresh([player])[0] if player else None

    async def soft_delete_player(self, player_id: uuid.UUID) -> bool:
        """Soft delete a player (sets is_deleted=True). Delegates to PlayerRepository."""
        return await self._player_repo.soft_delete_player(player_id)

    async def get_user_by_username_case_insensitive(self, username: str) -> User | None:
        """
        Get a user by username (case-insensitive).

        MULTI-CHARACTER: Usernames are stored case-sensitively but checked case-insensitively for uniqueness.
        """
        return await fetch_user_by_username_case_insensitive(username)

    async def save_player(self, player: Player) -> None:
        """Save a player. Delegates to PlayerRepository."""
        return await self._player_repo.save_player(player)

    async def list_players(self) -> list[Player]:
        """List all players. Delegates to PlayerRepository."""
        await self._ensure_room_cache_loaded()  # validate_and_fix_player_room checks the cache
        return self._fresh(await self._player_repo.list_players())

    def get_room_by_id(self, room_id: str) -> Room | None:
        """
        Get a room by ID. Checks instance manager first, then cache.

        Instanced room IDs (instance_*) are looked up via InstanceManager.
        Static rooms are resolved from the room cache.
        """
        if self._instance_manager and room_id and room_id.startswith("instance_"):
            inst_room = self._instance_manager.get_room_by_id(room_id)
            if inst_room is not None:
                return inst_room
        return self._room_repo.get_room_by_id(room_id)

    async def warmup_room_cache(self) -> None:
        """
        Warm up the room cache during application startup.

        This method should be called during app startup to preload the room cache
        and warm up the database connection pool.
        """
        await self._ensure_room_cache_loaded()

    def list_rooms(self) -> list[Room]:
        """
        List all rooms from the cache. Delegates to RoomRepository.

        Returns:
            list[Room]: List of all cached rooms
        """
        return self._room_repo.list_rooms()

    async def async_list_rooms(self) -> list[Room]:
        """
        List all rooms from the cache. Delegates to RoomRepository.

        Returns:
            list[Room]: List of all cached rooms

        Note: This is async for API consistency, though the underlying
        operation is synchronous as rooms are cached in memory.
        """
        # RoomRepository.list_rooms() is synchronous but we expose it as async
        # for consistency with the async API surface
        return self._room_repo.list_rooms()

    async def get_players_in_room(self, room_id: str) -> list[Player]:
        """Get all players in a specific room. Delegates to PlayerRepository."""
        await self._ensure_room_cache_loaded()  # validate_and_fix_player_room checks the cache
        return await self._player_repo.get_players_in_room(room_id)

    async def get_players_batch(self, player_ids: list[uuid.UUID]) -> dict[uuid.UUID, Player]:
        """
        Get multiple players by IDs in a single batch query.

        This method uses a single database query with IN clause instead of
        N individual queries, significantly improving performance.

        Args:
            player_ids: List of player UUIDs to retrieve

        Returns:
            dict: Mapping of player_id (as UUID) to Player object (only includes found players)
        """
        # Ensure room cache is loaded before validation (validate_and_fix_player_room checks cache)
        await self._ensure_room_cache_loaded()
        if not player_ids:
            return {}
        if self._player_reader is not None:
            return await self._player_reader.many(player_ids, self._player_repo.get_players_batch)

        # Use repository batch method which uses single query with IN clause
        players_list = await self._player_repo.get_players_batch(player_ids)

        # Convert list to dict keyed by UUID (Player.player_id is str type, convert to UUID for dict key)
        return {uuid.UUID(player.player_id): player for player in players_list}

    async def delete_player(self, player_id: uuid.UUID) -> bool:
        """Delete a player. Delegates to PlayerRepository."""
        return await self._player_repo.delete_player(player_id)

    async def update_player_last_active(self, player_id: uuid.UUID, last_active: datetime | None = None) -> None:
        """Record a player's activity (now, unless given) as a player registry unit; the sweep writes it."""
        if self._last_active_toucher is None:
            # Wiring is missing (the combat bundle sets it at startup): never fall back to writing the row directly.
            raise RuntimeError("Last-active toucher not wired; cannot record player activity")
        await self._last_active_toucher(player_id, last_active or datetime.now(UTC))

    async def get_professions(self) -> list[Profession]:
        """Get all available professions using SQLAlchemy ORM."""
        return await fetch_professions()

    async def get_profession_by_id(self, profession_id: int) -> Profession | None:
        """Get a profession by ID. Delegates to ProfessionRepository."""
        return await self._profession_repo.get_profession_by_id(profession_id)

    def validate_and_fix_player_room(self, player: Player) -> bool:
        """Validate and fix player room if needed. Delegates to PlayerRepository."""
        return self._player_repo.validate_and_fix_player_room(player)

    async def get_current_lcd(self, player_id: uuid.UUID) -> int:
        """The player's lucidity from the player registry, or the starting 100 if they have never had a change."""
        if self._lucidity_reader is None:
            # Wiring is missing (the combat bundle sets it at startup): never read a store the registry may be ahead of.
            raise RuntimeError("Lucidity reader not wired; cannot read lucidity")
        return await self._lucidity_reader(player_id)

    async def apply_lucidity_loss(self, player: Player, amount: int, source: str = "unknown") -> None:
        """Lower a player's lucidity through LucidityService (tiers, catatonia, delirium, the adjustment log)."""
        await self._adjust_lucidity(uuid.UUID(str(player.player_id)), -amount, source)

    async def apply_lucidity_gain(self, player: Player, amount: int, source: str = "unknown") -> None:
        """Raise a player's lucidity through LucidityService."""
        await self._adjust_lucidity(uuid.UUID(str(player.player_id)), amount, source)

    async def _adjust_lucidity(self, player_id: uuid.UUID, delta: int, source: str) -> None:
        if not delta:
            return
        if self._lucidity_adjuster is None:
            # Wiring is missing (the combat bundle sets it at startup): never fall back to a second store.
            raise RuntimeError("Lucidity adjuster not wired; cannot change lucidity")
        await self._lucidity_adjuster(player_id, delta, source)

    async def apply_fear(self, player: Player, amount: int, source: str = "unknown") -> None:
        """Add fear to a player, as one player registry unit."""
        await self._adjust_stat(uuid.UUID(str(player.player_id)), "fear", amount, f"{source}: fear increase")

    async def adjust_corruption(
        self, player_id: uuid.UUID, delta: int, *, reason_code: str, **options: Unpack[CorruptionAdjustOptions]
    ) -> CorruptionUpdateResult:
        """Change a player's corruption through CorruptionService (clamp, permanence floor, ledger, tier cache)."""
        if self._corruption_service is None:  # never fall back to writing stats directly
            raise RuntimeError("Corruption service not wired (the combat bundle sets it); cannot change corruption")
        return await self._corruption_service.apply_corruption_adjustment(
            player_id, delta, reason_code=reason_code, **options
        )

    async def gain_occult_knowledge(self, player: PlayerData, amount: int, source: str = "unknown") -> None:
        """Add occult knowledge to a player, as one player registry unit."""
        await self._adjust_stat(
            uuid.UUID(str(player.player_id)), "occult_knowledge", amount, f"{source}: occult knowledge gain"
        )

    async def _adjust_stat(self, player_id: uuid.UUID, key: str, delta: int, reason: str) -> None:
        if self._stat_adjuster is None:
            # Wiring is missing (the combat bundle sets it at startup): never fall back to writing stats directly.
            raise RuntimeError("Stat adjuster not wired; cannot change player stats")
        await self._stat_adjuster(player_id, key, delta, reason)

    def _health(self) -> DpAdjusting:
        if self._health_service is None:  # never fall back to writing stats directly
            raise RuntimeError("Health service not wired (the combat bundle sets it); cannot change DP")
        return self._health_service

    async def heal_player(self, player: PlayerData, amount: int) -> None:
        """Heal a player through PlayerHealthService, mirroring the new DP onto ``player``."""
        change = await self._health().heal(uuid.UUID(str(player.player_id)), amount)
        player.apply_stat_changes(change.changes)

    async def damage_player(self, player: PlayerData, amount: int, damage_type: str = "physical") -> None:
        """Damage a player through PlayerHealthService, mirroring the new DP onto ``player``."""
        change = await self._health().damage(uuid.UUID(str(player.player_id)), amount, damage_type)
        player.apply_stat_changes(change.changes)

    # Player effects (ADR-019, ADR-029 steps 3b-i and 6d): the player registry owns the rows
    def _effects(self) -> PlayerEffectsWriting:
        if self._effects_service is None:  # never fall back to writing the rows directly
            raise RuntimeError("Effects service not wired (the combat bundle sets it); cannot change effects")
        return self._effects_service

    async def add_player_effect(
        self,
        player_id: uuid.UUID | str,
        effect_type: str,
        category: str,
        remaining_seconds: int | None,
        options: PlayerEffectOptions | None = None,
    ) -> str:
        """Add a player effect lasting ``remaining_seconds`` online game seconds (None = until removed). Returns its id."""
        return await self._effects().add(player_id, effect_type, category, remaining_seconds, options)

    async def remove_player_effects_by_type(self, player_id: uuid.UUID | str, effect_type: str) -> int:
        """Remove every effect of one type on a player; returns how many."""
        return await self._effects().remove_by_type(player_id, effect_type)

    async def get_player_ids_with_effects(self, player_ids: Sequence[uuid.UUID]) -> list[uuid.UUID]:
        """Which of these players have an effect with time left (the status-effect tick's candidates)."""
        return await self._player_effect_repo.player_ids_with_active_effects(player_ids)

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
