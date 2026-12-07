"""A detached, plain-Python player record, and the state logic it shares with the ORM ``Player`` (ADR-029 step 9e).

The persistence layer's player reads come from the registry as copies (step 9d-1c). A copy needs no SQLAlchemy: no
session, no lazy relationships, no change tracking. ``PlayerSnapshot`` is that copy with the same accessors as the ORM
``Player``, so the code that reads or mirrors onto one does not care which it has (``PlayerData`` is what both are).
The accessors' logic lives here as functions, and the ORM ``Player`` calls them too, so there is one implementation.

Nothing here saves anything: a player's rows are written only through the registry.
"""

from __future__ import annotations

import json
import uuid
from collections.abc import Mapping, Sequence
from datetime import datetime
from typing import cast, override

from ..utils.int_coercion import coerce_int
from .player_dp import DpChange, decayed, restored, set_to

DEFAULT_ROOM_ID = "earth_arkhamcity_sanitarium_room_foyer_001"

# What ``get_stats`` returns for a row whose stats cannot be read at all.
_FALLBACK_STATS: dict[str, object] = {
    "strength": 50,
    "dexterity": 50,
    "constitution": 50,
    "size": 50,
    "intelligence": 50,
    "power": 50,
    "education": 50,
    "charisma": 50,
    "luck": 50,
    "occult": 0,
    "corruption": 0,
    "current_dp": 20,  # DP max = (CON + SIZ) / 5 = (50 + 50) / 5 = 20
    "magic_points": 10,  # MP max = ceil(POW * 0.2) = ceil(50 * 0.2) = 10
    "position": "standing",
}


def stats_int(stats: Mapping[str, object], key: str, default: int = 0) -> int:
    """Coerce a JSONB stat value to int for DP and combat helpers."""
    return coerce_int(stats.get(key, default), default=default)


def read_stats(raw: object) -> tuple[dict[str, object], bool]:
    """The stats dict for a stored value (a dict, or legacy JSON text), and whether it needs writing back.

    A value that cannot be read gives the default stats and nothing to write back. A dict without ``position`` gets
    ``standing`` added in place, and the second item is True so the caller can store it.
    """
    try:
        if isinstance(raw, str):  # legacy rows stored the JSON as text
            loaded = cast(object, json.loads(raw))
        else:
            loaded = raw
        if not isinstance(loaded, dict):
            raise TypeError(f"Unexpected stats type: {type(loaded)}")
        stats = cast(dict[str, object], loaded)
    except json.JSONDecodeError, TypeError, AttributeError:
        return dict(_FALLBACK_STATS), False
    if "position" not in stats:
        stats["position"] = "standing"
        return stats, True
    return stats, False


def read_inventory(value: object) -> list[dict[str, object]]:
    """The carried stacks for a stored value: a list, or JSON text (the database form); anything else is empty."""
    try:
        if isinstance(value, list):
            return cast(list[dict[str, object]], value)
        if isinstance(value, str):
            return cast(list[dict[str, object]], json.loads(value))
        return []
    except json.JSONDecodeError, TypeError, AttributeError:
        return []


def dump_inventory(inventory: Sequence[Mapping[str, object]]) -> str:
    """The JSON text stored for a carried-stacks list (item instance ids are UUIDs)."""

    def default(value: object) -> str:
        if isinstance(value, uuid.UUID):
            return str(value)
        raise TypeError(f"Object of type {type(value).__name__} is not JSON serializable")

    return json.dumps(list(inventory), default=default)


def read_equipped(cached: object | None, stored_json: object | None) -> tuple[dict[str, object], bool]:
    """The equipped mapping, and whether the caller should keep it as its cached copy.

    ``cached`` is a copy already held (a dict, or JSON text); without one, ``stored_json`` (the inventory record's
    ``equipped_json``) is parsed, and nothing readable gives an empty mapping that is not worth caching.
    """
    if cached is None:
        if isinstance(stored_json, str):
            try:
                parsed = cast(object, json.loads(stored_json))
            except json.JSONDecodeError, TypeError, AttributeError:
                return {}, False
            if isinstance(parsed, dict):
                return cast(dict[str, object], parsed), True
        return {}, False
    if isinstance(cached, str):
        try:
            return cast(dict[str, object], json.loads(cached)), True
        except json.JSONDecodeError, TypeError, AttributeError:
            return {}, True
    return cast(dict[str, object], cached), False


def health_state(stats: Mapping[str, object]) -> str:
    """``alive`` (DP > 0), ``mortally_wounded`` (0 >= DP > -10) or ``dead`` (DP <= -10)."""
    current_dp = stats_int(stats, "current_dp", 0)
    if current_dp > 0:
        return "alive"
    if current_dp > -10:
        return "mortally_wounded"
    return "dead"


def combat_stats(stats: Mapping[str, object]) -> dict[str, int]:
    """Current DP, max DP and dexterity for combat participants."""
    default_max_dp = (stats_int(stats, "constitution", 50) + stats_int(stats, "size", 50)) // 5
    return {
        "current_dp": stats_int(stats, "current_dp", 20),
        "max_dp": stats_int(stats, "max_dp", default_max_dp),
        "dexterity": stats_int(stats, "dexterity", 10),
    }


def health_percentage(stats: Mapping[str, object]) -> float:
    """Current DP as a percentage of max DP."""
    default_max_dp = (stats_int(stats, "constitution", 50) + stats_int(stats, "size", 50)) // 5
    max_dp = stats_int(stats, "max_dp", default_max_dp) or 20  # never divide by zero
    return float((stats_int(stats, "current_dp", 20) / max_dp) * 100)


class PlayerSnapshot:  # pylint: disable=too-many-instance-attributes,too-many-public-methods  # Reason: mirrors the players row and the ORM Player's accessors one for one
    """A detached copy of a player: the row's columns, the carried and equipped items, and the ORM Player's accessors.

    Mutators change this copy only (callers mirror a registry change onto the copy they hold); nothing is saved.
    """

    player_id: str
    user_id: str
    name: str
    inventory: str
    current_room_id: str
    respawn_room_id: str | None
    tutorial_instance_id: str | None
    experience_points: int
    level: int
    is_admin: int
    profession_id: int
    is_deleted: bool
    deleted_at: datetime | None
    created_at: datetime | None
    last_active: datetime | None
    stats: dict[str, object]
    equipped_json: str | None
    _equipped_items: dict[str, object] | None

    def __init__(  # pylint: disable=too-many-locals  # Reason: one keyword per column of the players row
        self,
        *,
        player_id: str,
        user_id: str,
        name: str,
        inventory: str = "[]",
        current_room_id: str = DEFAULT_ROOM_ID,
        respawn_room_id: str | None = DEFAULT_ROOM_ID,
        tutorial_instance_id: str | None = None,
        experience_points: int = 0,
        level: int = 1,
        is_admin: int = 0,
        profession_id: int = 0,
        is_deleted: bool = False,
        deleted_at: datetime | None = None,
        created_at: datetime | None = None,
        last_active: datetime | None = None,
        stats: dict[str, object] | None = None,
        equipped_json: str | None = None,
    ) -> None:
        self.player_id = player_id
        self.user_id = user_id
        self.name = name
        self.inventory = inventory
        self.current_room_id = current_room_id
        self.respawn_room_id = respawn_room_id
        self.tutorial_instance_id = tutorial_instance_id
        self.experience_points = experience_points
        self.level = level
        self.is_admin = is_admin
        self.profession_id = profession_id
        self.is_deleted = is_deleted
        self.deleted_at = deleted_at
        self.created_at = created_at
        self.last_active = last_active
        self.stats = {} if stats is None else stats
        self.equipped_json = equipped_json
        self._equipped_items = None

    @override
    def __repr__(self) -> str:
        return f"<PlayerSnapshot(player_id={self.player_id}, name={self.name}, level={self.level})>"

    def get_stats(self) -> dict[str, object]:
        """The stats dict (the stored one: changing it changes this copy)."""
        stats, changed = read_stats(self.stats)
        if changed:
            self.stats = stats
        return stats

    def set_stats(self, stats: dict[str, object]) -> None:
        """Replace this copy's stats."""
        self.stats = stats

    def get_inventory(self) -> list[dict[str, object]]:
        """The carried stacks."""
        return read_inventory(self.inventory)

    def set_inventory(self, inventory: Sequence[Mapping[str, object]]) -> None:
        """Replace this copy's carried stacks."""
        self.inventory = dump_inventory(inventory)

    def get_equipped_items(self) -> dict[str, object]:
        """The equipped mapping."""
        equipped, keep = read_equipped(self._equipped_items, self.equipped_json)
        if keep:
            self._equipped_items = equipped
        return equipped

    def set_equipped_items(self, equipped: Mapping[str, Mapping[str, object]]) -> None:
        """Replace this copy's equipped mapping."""
        self._equipped_items = dict(equipped)

    def is_alive(self) -> bool:
        """True while DP > 0."""
        return stats_int(self.get_stats(), "current_dp", 0) > 0

    def is_mortally_wounded(self) -> bool:
        """True while 0 >= DP > -10."""
        return 0 >= stats_int(self.get_stats(), "current_dp", 0) > -10

    def is_dead(self) -> bool:
        """True at -10 DP or below."""
        return stats_int(self.get_stats(), "current_dp", 0) <= -10

    def get_health_state(self) -> str:
        """``alive``, ``mortally_wounded`` or ``dead``."""
        return health_state(self.get_stats())

    def is_admin_user(self) -> bool:
        """True for an administrator."""
        return bool(self.is_admin)

    def set_admin_status(self, admin_status: bool) -> None:
        """Set this copy's admin flag."""
        self.is_admin = 1 if admin_status else 0

    def get_combat_stats(self) -> dict[str, int]:
        """Current DP, max DP and dexterity for combat participants."""
        return combat_stats(self.get_stats())

    def get_health_percentage(self) -> float:
        """Current DP as a percentage of max DP."""
        return health_percentage(self.get_stats())

    def apply_stat_changes(self, changes: Mapping[str, object]) -> None:
        """Set these stats keys (a DpChange's changes, mirrored from the registry onto this copy)."""
        stats = self.get_stats()
        stats.update(changes)
        self.set_stats(stats)

    def _apply(self, change: DpChange) -> DpChange:
        self.apply_stat_changes(change.changes)
        return change

    def apply_dp_decay(self, amount: int = 1) -> tuple[int, int, bool]:
        """Bleed ``amount`` DP while mortally wounded; returns (old_dp, new_dp, posture_changed)."""
        change = self._apply(decayed(self.get_stats(), amount))
        return (change.old_dp, change.new_dp, "position" in change.changes)

    def restore_to_full_health(self) -> int:
        """Full DP and standing, on respawn; returns the previous DP."""
        return self._apply(restored(self.get_stats())).old_dp

    def apply_dp_change(self, new_dp: int) -> tuple[int, bool, bool]:
        """Set an absolute DP; returns (old_dp, became_mortally_wounded, became_dead)."""
        change = self._apply(set_to(self.get_stats(), new_dp))
        return (change.old_dp, change.became_mortally_wounded, change.became_dead)
