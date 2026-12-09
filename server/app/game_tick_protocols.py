"""Protocol stubs and container access for game tick processing."""

# pylint: disable=missing-class-docstring,missing-function-docstring,too-few-public-methods  # Reason: PEP 544 Protocol stubs

from __future__ import annotations

import asyncio
import uuid
from collections.abc import Awaitable, Callable, Mapping
from dataclasses import dataclass
from typing import TYPE_CHECKING, Protocol, cast

from fastapi import FastAPI
from sqlalchemy.ext.asyncio import AsyncSession

from ..structured_logging.enhanced_logging_config import get_logger

if TYPE_CHECKING:
    from ..async_persistence import AsyncPersistenceLayer
    from ..events.event_types import PlayerDPDecayEvent
    from ..models.combat import CombatInstance
    from ..models.player_data import PlayerData
    from ..models.player_dp import DpChange
    from ..services.passive_lucidity_flux_service import PassiveLucidityFluxService

__all__ = [
    "EffectSecond",
    "_TickCombatService",
    "_TickConnectionManager",
    "_TickContainer",
    "_TickCorruptionFlux",
    "_TickDeathService",
    "_TickEventBus",
    "_TickMagicService",
    "_TickMpRegen",
    "_TickNpcLifecycle",
    "_TickNpcThreadManager",
    "_TickPlayerRegistry",
    "_TickRespawnService",
    "_app_container",
    "_online_player_ids",
    "_tick_online_players",
]


@dataclass(frozen=True, slots=True)
class EffectSecond:
    """What one second of one effect did inside the player's unit of work.

    ``effect`` is the effect as it stands now, or None once it has finished. ``applied`` says whether it had an impact.
    ``after`` is what to run once the unit has committed (notifications, narration): nothing is sent for a second that
    rolled back, and nothing is sent while the player's lock is held.
    """

    effect: dict[str, object] | None
    applied: bool
    after: tuple[Callable[[], Awaitable[None]], ...] = ()


class _TickConnectionManager(Protocol):
    online_players: dict[uuid.UUID, dict[str, object]]
    player_websockets: dict[uuid.UUID, list[str]]

    async def send_personal_message(self, player_id: uuid.UUID, event: dict[str, object]) -> dict[str, object]: ...


class _TickCombatService(Protocol):
    async def process_game_tick(self, current_tick: int) -> None: ...

    async def get_combat_by_participant(self, participant_id: uuid.UUID) -> CombatInstance | None: ...

    async def publish_player_dp_decay_event_to_nats(self, event: PlayerDPDecayEvent) -> bool: ...

    async def cleanup_stale_combats(self) -> int: ...


class _TickMagicService(Protocol):
    async def check_casting_progress(self, current_tick: int) -> None: ...


class _TickDeathService(Protocol):
    async def handle_player_death(
        self, player_id: uuid.UUID, death_location: str, killer_info: Mapping[str, object] | None
    ) -> bool: ...

    async def process_mortally_wounded_tick(self, player_id: uuid.UUID) -> DpChange | None: ...

    async def get_mortally_wounded_players(self, session: AsyncSession) -> list[PlayerData]: ...

    async def get_dead_players(self, session: AsyncSession) -> list[PlayerData]: ...


class _TickRespawnService(Protocol):
    async def move_player_to_limbo(self, player_id: uuid.UUID, death_location: str) -> bool: ...


class _TickEventBus(Protocol):
    def publish(self, event: object) -> None: ...


class _TickMpRegen(Protocol):
    async def process_tick_regeneration(self, player_id: uuid.UUID) -> Mapping[str, object]: ...


class _TickCorruptionFlux(Protocol):
    async def process_tick_for_player(self, player_id: uuid.UUID, tick_count: int) -> Mapping[str, object]: ...


class _TickNpcThreadManager(Protocol):
    players_present: asyncio.Event


class _TickNpcLifecycle(Protocol):
    respawn_queue: dict[str, Mapping[str, object]]
    thread_manager: _TickNpcThreadManager

    def periodic_maintenance(self) -> dict[str, object]: ...


class _TickPlayerRegistry(Protocol):
    def schedule_sweep(self) -> None: ...


class _TickContainer(Protocol):
    async_persistence: AsyncPersistenceLayer | None
    player_registry: _TickPlayerRegistry | None
    connection_manager: _TickConnectionManager | None
    combat_service: _TickCombatService | None
    magic_service: _TickMagicService | None
    player_death_service: _TickDeathService | None
    player_respawn_service: _TickRespawnService | None
    event_bus: _TickEventBus | None
    passive_lucidity_flux_service: PassiveLucidityFluxService | None
    passive_corruption_flux_service: _TickCorruptionFlux | None
    mp_regeneration_service: _TickMpRegen | None
    npc_lifecycle_manager: _TickNpcLifecycle | None


logger = get_logger("server.game_tick")


def _app_container(app: FastAPI) -> _TickContainer | None:
    """Return the DI container from app.state, or None if missing."""
    raw = getattr(app.state, "container", None)
    if raw is None:
        return None
    return cast(_TickContainer, raw)


def _online_player_ids(container: _TickContainer) -> list[uuid.UUID]:
    """Return currently online player UUIDs, or empty if no connection manager."""
    manager = container.connection_manager
    if manager is None:
        return []
    return list(manager.online_players.keys())


async def _tick_online_players(
    online_player_ids: list[uuid.UUID],
    tick_count: int,
    log_message: str,
    process_one: Callable[[str], Awaitable[bool]],
) -> None:
    """Run process_one(str(player_id)) for each online player and log successes."""
    processed_count = 0
    for player_id in online_player_ids:
        if await process_one(str(player_id)):
            processed_count += 1
    if processed_count > 0:
        logger.debug(log_message, tick_count=tick_count, players_processed=processed_count)
