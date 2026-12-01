"""
Game bundle: player, room, movement, exploration, user_manager, container_service,
caches, item services.

Depends on CoreBundle and RealtimeBundle (for nats_message_handler.user_manager). Temporal
services (holiday_service, schedule_service, mythos_tick_scheduler) live in TimeBundle (#635) --
the documented Temporal bounded context (docs/BOUNDED_CONTEXTS_AND_SERVICE_BOUNDARIES.md).
"""

# pyright: reportImportCycles=false
# Reason: container/main.py imports this module (function-scoped) to construct GameBundle;
# this file only imports ApplicationContainer under TYPE_CHECKING for parameter annotations.
# Same precedent as server/models/player.py and server/services/combat_service.py.

from __future__ import annotations

import uuid
from collections.abc import Collection, Mapping
from typing import TYPE_CHECKING, Any, Protocol, cast

from pydantic import ValidationError

from server.container.utils import decode_json_column
from server.structured_logging.enhanced_logging_config import get_logger

if TYPE_CHECKING:
    from server.async_persistence import AsyncPersistenceLayer
    from server.container.main import ApplicationContainer
    from server.events.event_bus import EventBus
    from server.game.items.item_factory import ItemFactory
    from server.game.items.item_grant import ItemGranter
    from server.game.player_registry import (
        AggregateLoader,
        DbSession,
        PinnedPlayers,
        PlayerAggregate,
        PlayerRegistry,
    )
    from server.game.skill_service import SkillService
    from server.realtime.connection_manager import ConnectionManager
    from server.services.instance_flush_service import InstanceFlushService
    from server.services.player_position_service import SupportsPlayerPersistence
    from server.services.user_manager import UserManager

logger = get_logger(__name__)


class _ConnectionRoster(Protocol):  # pylint: disable=too-few-public-methods  # Reason: Protocol stub
    """The container, as the pinned-player provider reads it."""

    connection_manager: object


def make_pinned_players(container: _ConnectionRoster) -> PinnedPlayers:
    """Who the player registry keeps in memory: the online roster, disconnect grace included (ADR-029 §3.1).

    Read on every use, so no connect or disconnect path has to pin or unpin anyone.
    """

    def pinned() -> Collection[uuid.UUID]:
        manager = cast("ConnectionManager | None", container.connection_manager)
        return manager.online_players.keys() if manager is not None else ()

    return pinned


def make_room_checked_loader(room_cache: Mapping[str, object], loader: AggregateLoader) -> AggregateLoader:
    """``loader``, moving a player whose saved room no longer exists to the Main Foyer (a lazy registry change)."""
    from server.persistence.repositories.player_repository_room import orphaned_room_fallback

    async def load(session: DbSession, player_id: uuid.UUID) -> PlayerAggregate | None:
        aggregate = await loader(session, player_id)
        if aggregate is None:
            return None
        row = aggregate.row
        fallback = orphaned_room_fallback(room_cache, row.current_room_id, row.tutorial_instance_id)
        if fallback is not None:
            logger.info(
                "Player in invalid room, moving to Main Foyer",
                player_id=str(player_id),
                invalid_room_id=row.current_room_id,
                fallback_room_id=fallback,
            )
            row.set_current_room_id(fallback)
        return aggregate

    return load


GAME_ATTRS = (
    "player_registry",
    "item_granter",
    "instance_manager",
    "instance_flush_service",
    "movement_service",
    "player_position_service",
    "follow_service",
    "party_service",
    "exploration_service",
    "player_service",
    "room_service",
    "user_manager",
    "container_service",
    "level_service",
    "skill_service",
    "item_catalog_service",
    "room_cache_service",
    "profession_cache_service",
    "item_prototype_registry",
    "item_factory",
    "quest_definition_repository",
    "quest_service",
    "emote_repository",
    "emote_service",
)


class GameBundle:  # pylint: disable=too-many-instance-attributes,too-few-public-methods
    """Game services: movement, player, room, user, container, caches, items."""

    player_registry: PlayerRegistry | None = None
    item_granter: ItemGranter | None = None
    instance_manager: Any = None
    instance_flush_service: InstanceFlushService | None = None
    movement_service: Any = None
    player_position_service: Any = None
    follow_service: Any = None
    party_service: Any = None
    exploration_service: Any = None
    player_service: Any = None
    room_service: Any = None
    user_manager: Any = None
    container_service: Any = None
    level_service: Any = None
    skill_service: SkillService | None = None
    # Reason: DYNAMIC_DISPATCH:di-container - GameBundle flattens heterogeneous services onto ApplicationContainer.
    # Appropriate because: sibling slots (skill_service, quest_service, ...) already use Any for the same
    # DI flatten surface; call sites narrow with isinstance/cast rather than a shared Protocol here.
    item_catalog_service: Any = None  # pyright: ignore[reportExplicitAny]
    room_cache_service: Any = None
    profession_cache_service: Any = None
    item_prototype_registry: Any = None
    item_factory: Any = None
    quest_definition_repository: Any = None
    quest_service: Any = None
    emote_repository: Any = None
    emote_service: Any = None

    @staticmethod
    def _require_core_services(container: ApplicationContainer) -> None:
        """Raise if core services are missing (required before GameBundle init)."""
        if (
            container.config is None
            or container.persistence is None
            or container.async_persistence is None
            or container.database_manager is None
        ):
            raise RuntimeError("Core services must be initialized before GameBundle")

    def _wire_user_manager_after_init(
        self,
        follow_service: Any,
        nats_message_handler: Any,
        user_manager: Any,
    ) -> None:
        """Wire user_manager into follow_service and nats_message_handler when present."""
        if follow_service is not None:
            follow_service._user_manager = user_manager  # pylint: disable=protected-access  # Reason: FollowService requires UserManager set after bundle init order
        if nats_message_handler is not None:
            nats_message_handler.user_manager = user_manager
            nats_message_handler.party_service = self.party_service
            # #679: NATSMessageHandler.__init__ builds its own MessageFilteringHelper before
            # user_manager is available (RealtimeBundle runs before GameBundle); without this,
            # the helper never learns about the real UserManager and always falls back to a
            # fresh default instance instead of the shared, container-owned one.
            filtering_helper = getattr(nats_message_handler, "_filtering_helper", None)
            if filtering_helper is not None:
                filtering_helper.user_manager = user_manager

    def _wire_item_registry_to_player_service(self) -> None:
        """Set item prototype registry on player service when both are available."""
        if self.item_prototype_registry and self.player_service:
            self.player_service.set_item_prototype_registry(self.item_prototype_registry)

    def _initialize_caching_services(self, persistence: Any) -> None:
        """Create room and profession cache services; set to None on RuntimeError."""
        try:
            from server.caching.cache_service import ProfessionCacheService, RoomCacheService

            self.room_cache_service = RoomCacheService(persistence)
            self.profession_cache_service = ProfessionCacheService(persistence)
            logger.info("Caching services initialized")
        except RuntimeError as e:
            logger.warning("Caching services initialization failed - will use persistence directly", error=str(e))
            self.room_cache_service = None
            self.profession_cache_service = None

    def _init_player_registry(self, container: ApplicationContainer) -> None:
        """Build the authoritative player registry (ADR-029); its sweep runs from the game tick loop."""
        from server.config import get_config
        from server.database import get_session_maker
        from server.game.player_registry import (  # pylint: disable=redefined-outer-name  # Reason: runtime import of the TYPE_CHECKING name, kept local like this bundle's other services
            PlayerRegistry,
            RegistrySettings,
            SessionFactory,
            load_player_aggregate,
        )

        game = get_config().game
        # pylint: disable=no-member  # Reason: Pydantic model fields are dynamically accessible; pylint sees FieldInfo
        event_bus = cast("EventBus | None", container.event_bus)
        persistence = cast("AsyncPersistenceLayer", container.async_persistence)
        self.player_registry = PlayerRegistry(
            cast(SessionFactory, get_session_maker()),
            loader=make_room_checked_loader(persistence.room_cache, load_player_aggregate),
            pinned=make_pinned_players(container),
            publish=event_bus.publish if event_bus is not None else None,
            settings=RegistrySettings(
                idle_ttl_seconds=game.player_registry_idle_ttl_seconds,
                flush_concurrency=game.player_registry_flush_concurrency,
                failure_alert_after=game.player_registry_failure_alert_after,
                retry_base_seconds=float(game.save_interval),
            ),
        )
        # pylint: enable=no-member
        from server.game.items.item_grant import (
            ItemGranter,  # pylint: disable=redefined-outer-name  # Reason: runtime import of the TYPE_CHECKING name, kept local like this bundle's other services
        )
        from server.services.inventory_service import InventoryService

        # A provider, not the factory: item services load prototypes later in initialize().
        self.item_granter = ItemGranter(
            self.player_registry, lambda: cast("ItemFactory | None", self.item_factory), InventoryService()
        )

    def _init_movement_layer(self, container: ApplicationContainer) -> None:
        """Wire exploration, movement, follow, and party services."""
        async_persistence = container.async_persistence
        event_bus = container.event_bus
        from server.game.movement_service import MovementService
        from server.services.exploration_service import ExplorationService

        self.exploration_service = ExplorationService(database_manager=container.database_manager)
        from server.game.instance_manager import InstanceManager

        instance_manager = InstanceManager(
            room_cache=async_persistence._room_cache,  # pylint: disable=protected-access  # Reason: shared room cache for templates
            event_bus=event_bus,
        )
        async_persistence.set_instance_manager(instance_manager)
        self.instance_manager = instance_manager
        from server.services.instance_flush_service import (  # pylint: disable=redefined-outer-name  # Reason: runtime import of the TYPE_CHECKING name, kept local like this bundle's other services
            InstanceFlushService,
        )

        # Floor drops live on the realtime room manager (bundle initialized before this one); the
        # connection manager also flushes a departing player's tutorial instance.
        realtime = cast("ConnectionManager | None", getattr(container, "connection_manager", None))
        if self.player_registry is None:
            raise RuntimeError("The player registry must be built before the instance flush service")
        flusher = InstanceFlushService(
            instance_manager,
            realtime.room_manager if realtime else None,
            cast("AsyncPersistenceLayer", async_persistence),
            self.player_registry,
        )
        self.instance_flush_service = flusher
        if realtime is not None:
            realtime.instance_flush_service = flusher
        self.movement_service = MovementService(
            event_bus=event_bus,
            async_persistence=async_persistence,
            exploration_service=self.exploration_service,
            instance_manager=instance_manager,
            instance_flush=flusher,
            player_registry=self.player_registry,
        )
        from server.game.follow_service import FollowService
        from server.services.player_position_service import PlayerPositionService

        connection_manager = getattr(container, "connection_manager", None)
        alias_storage = getattr(container, "alias_storage", None)
        self.player_position_service = PlayerPositionService(
            cast("SupportsPlayerPersistence", async_persistence),
            connection_manager,
            alias_storage,
            self.player_registry,
        )
        self.follow_service = FollowService(
            event_bus=event_bus,
            movement_service=self.movement_service,
            user_manager=None,
            connection_manager=connection_manager,
            async_persistence=async_persistence,
            player_position_service=self.player_position_service,
        )
        from server.game.party_service import PartyService

        self.party_service = PartyService(
            event_bus=event_bus,
            connection_manager=connection_manager,
            async_persistence=async_persistence,
        )
        logger.info("Exploration, movement, follow and party services initialized")

    def _init_quest_service(self) -> None:
        from server.game.quest import QuestService
        from server.persistence.repositories.quest_definition_repository import QuestDefinitionRepository

        if self.player_registry is None:
            raise RuntimeError("The player registry must be built before the quest service")
        definition_repository = QuestDefinitionRepository()
        self.quest_definition_repository = definition_repository
        self.quest_service = QuestService(
            quest_definition_repository=definition_repository,
            player_registry=self.player_registry,
            level_service=self.level_service,
            spell_learning_service=None,
            item_granter=self.item_granter,
        )

    def _init_player_quest_layer(self, container: ApplicationContainer) -> None:
        """Wire player/room/user, container, skill, level, and quest services."""
        persistence = container.persistence
        async_persistence = container.async_persistence
        from server.game.player_service import PlayerService
        from server.game.room_service import RoomService
        from server.services.user_manager import UserManager

        self.player_service = PlayerService(persistence=persistence, player_registry=self.player_registry)
        self.room_service = RoomService(persistence=persistence)
        self.user_manager = UserManager(
            async_persistence=cast("AsyncPersistenceLayer | None", async_persistence),
            player_registry=self.player_registry,
        )
        self._wire_user_manager_after_init(self.follow_service, container.nats_message_handler, self.user_manager)
        from server.services.container_service import ContainerService

        self.container_service = ContainerService(persistence=persistence)
        from server.game.skill_service import (  # pylint: disable=redefined-outer-name  # Reason: runtime import of the TYPE_CHECKING name, kept local like this bundle's other services
            SkillService,
        )
        from server.persistence.repositories.player_skill_repository import PlayerSkillRepository
        from server.persistence.repositories.skill_repository import SkillRepository
        from server.persistence.repositories.skill_use_log_repository import SkillUseLogRepository

        skill_service = SkillService(
            skill_repository=SkillRepository(),
            player_skill_repository=PlayerSkillRepository(),
            skill_use_log_repository=SkillUseLogRepository(),
            persistence=async_persistence,
        )
        self.skill_service = skill_service
        from server.game.item_catalog_service import ItemCatalogService
        from server.persistence.repositories.item_catalog_repository import ItemCatalogRepository

        self.item_catalog_service = ItemCatalogService(ItemCatalogRepository())

        async def _skill_improvement_on_level_up(player_id: uuid.UUID, new_level: int) -> None:
            await skill_service.run_improvement_rolls(player_id, new_level)

        from server.game.level_service import LevelService

        if self.player_registry is None:
            raise RuntimeError("The player registry must be built before the level service")
        self.level_service = LevelService(self.player_registry, level_up_hook=_skill_improvement_on_level_up)
        self._init_quest_service()
        logger.info("Container, level, skill and quest services initialized")

    async def _init_emote_service(self) -> None:
        """Create the emote repository/service and load predefined emotes once, at startup.

        Matches SpellRegistry's pattern (server/container/bundles/magic.py): construct, then
        await load once here rather than reconstructing and reloading on every emote command
        (#624 -- the previous EmoteService reloaded from a hand-rolled connection on every call).
        """
        from server.game.emote_service import EmoteService
        from server.persistence.repositories.emote_repository import EmoteRepository

        self.emote_repository = EmoteRepository()
        self.emote_service = EmoteService(self.emote_repository)
        await self.emote_service.load_emotes()
        logger.info("EmoteService initialized and loaded", emote_count=len(self.emote_service.emotes))

    async def _load_player_mutes(self) -> None:
        """Fill UserManager's in-memory mute index from the database (#681)."""
        from server.exceptions import DatabaseError

        user_manager = cast("UserManager | None", self.user_manager)
        if user_manager is None:
            return
        try:
            _ = await user_manager.load_all_mutes()
        except DatabaseError as e:
            # Degrade to "no mutes known" rather than refusing to start; new mutes still persist.
            logger.error("Failed to load player mutes; starting with none", error=str(e))

    async def initialize(self, container: ApplicationContainer) -> None:
        """Initialize game services. Requires Core and Realtime."""
        self._require_core_services(container)
        logger.debug("Initializing gameplay services...")
        self._init_player_registry(container)
        self._init_movement_layer(container)
        logger.debug("Initializing game services...")
        self._init_player_quest_layer(container)
        await self._load_player_mutes()
        logger.info("Game services initialized")
        await self._initialize_item_services(container)
        self._wire_item_registry_to_player_service()
        logger.debug("Initializing caching services...")
        self._initialize_caching_services(container.persistence)
        logger.debug("Initializing emote service...")
        await self._init_emote_service()

    def _handle_item_prototypes_db_error(self, exc: Exception) -> None:
        """On SQLAlchemyError: log, optionally warn about schema/DDL, and clear item registry/factory."""
        logger.error(
            "Failed to load item prototypes from PostgreSQL database",
            error=str(exc),
            error_type=type(exc).__name__,
        )
        if "does not exist" in str(exc).lower() or "UndefinedTableError" in type(exc).__name__:
            logger.warning(
                "Ensure POSTGRES_SEARCH_PATH is set (e.g. mythos_dev in .env.local) and that "
                + 'the schema DDL has been applied (e.g. psql -d mythos_dev -c "SET search_path '
                + 'TO mythos_dev;" -f db/schema.sql)',
            )
        self.item_prototype_registry = None
        self.item_factory = None

    def _build_prototype_payload(self, db_prototype: Any) -> dict[str, Any]:
        """Build a single item prototype payload from a DB row for validation."""
        return {
            "prototype_id": db_prototype.prototype_id,
            "name": db_prototype.name,
            "short_description": db_prototype.short_description,
            "long_description": db_prototype.long_description,
            "item_type": db_prototype.item_type,
            "weight": float(db_prototype.weight) if db_prototype.weight is not None else 0.0,
            "base_value": int(db_prototype.base_value) if db_prototype.base_value is not None else 0,
            "durability": int(db_prototype.durability) if db_prototype.durability is not None else None,
            "flags": decode_json_column(db_prototype.flags, list),
            "wear_slots": decode_json_column(db_prototype.wear_slots, list),
            "stacking_rules": decode_json_column(db_prototype.stacking_rules, dict),
            "usage_restrictions": decode_json_column(db_prototype.usage_restrictions, dict),
            "effect_components": decode_json_column(db_prototype.effect_components, list),
            "metadata": decode_json_column(db_prototype.metadata_payload, dict),
            "tags": decode_json_column(db_prototype.tags, list),
        }

    async def _initialize_item_services(self, container: ApplicationContainer) -> None:  # pylint: disable=too-many-locals
        """Load item prototypes from PostgreSQL and create item factory."""
        from sqlalchemy import select
        from sqlalchemy.exc import SQLAlchemyError

        from server.game.items.item_factory import ItemFactory
        from server.game.items.models import ItemPrototypeModel
        from server.game.items.prototype_registry import PrototypeRegistry
        from server.models.item import ItemPrototype

        database_manager = container.database_manager
        if not database_manager:
            logger.warning("Database manager not initialized; item services will remain unavailable")
            self.item_prototype_registry = None
            self.item_factory = None
            return

        prototypes: dict[str, ItemPrototypeModel] = {}
        invalid_entries: list[dict[str, Any]] = []

        try:
            session_maker = database_manager.get_session_maker()
            async with session_maker() as session:
                result = await session.execute(select(ItemPrototype))
                item_prototypes = result.scalars().all()

                for db_prototype in item_prototypes:
                    payload = self._build_prototype_payload(db_prototype)
                    try:
                        prototype = ItemPrototypeModel.model_validate(payload)
                        prototypes[prototype.prototype_id] = prototype
                    except ValidationError as exc:
                        logger.warning(
                            "Invalid item prototype skipped during initialization",
                            prototype_id=payload.get("prototype_id"),
                            error=str(exc),
                        )
                        invalid_entries.append({"prototype_id": payload.get("prototype_id"), "error": str(exc)})

            registry = PrototypeRegistry(prototypes, invalid_entries)
            self.item_prototype_registry = registry
            self.item_factory = ItemFactory(registry)
            logger.info(
                "Item services initialized from PostgreSQL",
                prototype_count=len(prototypes),
                invalid_count=len(invalid_entries),
            )
        except SQLAlchemyError as exc:
            self._handle_item_prototypes_db_error(exc)
