"""The single runner for scripted actions (dialogue node actions, container on_put).

The vocabulary lives in ``schemas.scripted_actions``. Actions run in order; one that fails is logged and skipped so a
broken quest store cannot strand a player mid-scene.
"""

from __future__ import annotations

import uuid
from collections.abc import Sequence
from dataclasses import dataclass
from typing import TYPE_CHECKING, Protocol

from ..models.player_snapshot import PlayerSnapshot
from ..schemas.scripted_actions import (
    ApplyEffectAction,
    CorruptionAtLeastAction,
    DebriefAction,
    NarrateAction,
    QuestActivityAction,
    ScriptedAction,
    StartQuestAction,
)
from ..services.corruption_service import CorruptionPersistence
from ..services.debrief_service import perform_debrief
from ..services.lucidity_service import CatatoniaObserverProtocol
from ..structured_logging.enhanced_logging_config import get_logger
from ..utils.int_coercion import coerce_int
from .chat_npc_system import deliver_personal_quest, deliver_personal_system
from .effect_store import PlayerEffects

if TYPE_CHECKING:
    from .player_registry import PlayerRegistry

logger = get_logger(__name__)


class QuestActionService(Protocol):
    """The slice of QuestService the runner drives."""

    async def start_quest(self, player_id: uuid.UUID, quest_id: str) -> dict[str, object]:
        """Start a quest for the player."""
        ...  # pylint: disable=unnecessary-ellipsis  # Reason: basedpyright requires an explicit stub body for a non-None Protocol return type

    async def record_complete_activity(self, player_id: uuid.UUID, activity_target: str) -> None:
        """Record a complete_activity event."""


@dataclass(frozen=True)
class ScriptedActionContext:
    """Who the script acts on and the services it may touch."""

    player: PlayerSnapshot
    persistence: CorruptionPersistence
    quest_service: QuestActionService | None = None
    catatonia_observer: CatatoniaObserverProtocol | None = None
    player_registry: PlayerRegistry | None = None


async def _apply_effect(action: ApplyEffectAction, ctx: ScriptedActionContext) -> None:
    if ctx.player_registry is None:
        logger.warning("Apply-effect action skipped: no player registry", player_id=str(ctx.player.player_id))
        return
    _ = await PlayerEffects(ctx.player_registry).add_content(uuid.UUID(str(ctx.player.player_id)), action.effect)


async def _corruption_at_least(action: CorruptionAtLeastAction, ctx: ScriptedActionContext) -> None:
    current = coerce_int(ctx.player.get_stats().get("corruption", 0), default=0)
    if current >= action.value:
        return
    result = await ctx.persistence.adjust_corruption(
        uuid.UUID(str(ctx.player.player_id)), action.value - current, reason_code=action.reason
    )
    # The service changes the registry's copy of the player; mirror the new value onto ours so the rest of the
    # script reads it.
    stats = ctx.player.get_stats()
    stats["corruption"] = result.new_value
    ctx.player.set_stats(stats)


async def _debrief(action: DebriefAction, ctx: ScriptedActionContext) -> None:
    if ctx.player_registry is None:
        logger.warning("Debrief action skipped: no player registry", player_id=str(ctx.player.player_id))
        return
    outcome = await perform_debrief(
        ctx.player, ctx.player_registry, wants_therapy=action.therapy, catatonia_observer=ctx.catatonia_observer
    )
    _ = await deliver_personal_system(uuid.UUID(str(ctx.player.player_id)), outcome.message)


async def _run_one(action: ScriptedAction, ctx: ScriptedActionContext) -> None:
    player_id = uuid.UUID(str(ctx.player.player_id))
    match action:
        case NarrateAction():
            _ = await deliver_personal_quest(player_id, action.text)
        case ApplyEffectAction():
            await _apply_effect(action, ctx)
        case CorruptionAtLeastAction():
            await _corruption_at_least(action, ctx)
        case StartQuestAction():
            if ctx.quest_service is not None:
                _ = await ctx.quest_service.start_quest(player_id, action.quest_id)
        case QuestActivityAction():
            if ctx.quest_service is not None:
                await ctx.quest_service.record_complete_activity(player_id, action.target)
        case DebriefAction():
            await _debrief(action, ctx)


async def run_scripted_actions(actions: Sequence[ScriptedAction], ctx: ScriptedActionContext) -> None:
    """Run ``actions`` in order against ``ctx.player``; a failing action is logged and skipped."""
    for action in actions:
        try:
            await _run_one(action, ctx)
        except Exception as e:  # pylint: disable=broad-exception-caught  # Reason: one bad action must not strand the scene
            logger.error("Scripted action failed", action_type=action.type, error=str(e))
