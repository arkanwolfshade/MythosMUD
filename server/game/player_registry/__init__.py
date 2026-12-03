"""The authoritative in-memory player registry (ADR-029)."""

from .aggregate import (
    PlayerAggregate,
    PlayerCooldownsView,
    PlayerEffectsView,
    PlayerExposureView,
    PlayerInventoryView,
    PlayerLucidityView,
    PlayerQuestsView,
    PlayerRowView,
    PlayerView,
)
from .part import DbSession, Part, PartWrite
from .player_cooldowns import REPLACE_CORRUPTION_COOLDOWNS_SQL, PlayerCooldownsPart
from .player_effects import EffectData, PlayerEffectsPart
from .player_exposure import Exposure, PlayerExposurePart
from .player_inventory import InventoryData, PlayerInventoryPart
from .player_ledger import PlayerLedgerPart
from .player_lucidity import LucidityData, PlayerLucidityPart
from .player_quests import PlayerQuestsPart, QuestInstanceData
from .player_row import PlayerRowData, PlayerRowPart, fetch_player_id_by_name, fetch_player_row
from .registry import (
    AggregateLoader,
    LockOrderError,
    PinnedPlayers,
    PlayerNotFoundError,
    PlayerRegistry,
    RegistrySettings,
    SessionFactory,
    load_player_aggregate,
)

__all__ = [
    "REPLACE_CORRUPTION_COOLDOWNS_SQL",
    "AggregateLoader",
    "DbSession",
    "EffectData",
    "Exposure",
    "InventoryData",
    "LockOrderError",
    "LucidityData",
    "Part",
    "PartWrite",
    "PinnedPlayers",
    "PlayerAggregate",
    "PlayerCooldownsPart",
    "PlayerCooldownsView",
    "PlayerEffectsPart",
    "PlayerEffectsView",
    "PlayerExposurePart",
    "PlayerExposureView",
    "PlayerLedgerPart",
    "PlayerInventoryPart",
    "PlayerInventoryView",
    "PlayerLucidityPart",
    "PlayerLucidityView",
    "PlayerNotFoundError",
    "PlayerQuestsPart",
    "PlayerQuestsView",
    "PlayerRegistry",
    "PlayerRowData",
    "PlayerRowPart",
    "PlayerRowView",
    "PlayerView",
    "QuestInstanceData",
    "RegistrySettings",
    "SessionFactory",
    "fetch_player_id_by_name",
    "fetch_player_row",
    "load_player_aggregate",
]
