"""
Player model for game data.

This module defines the Player model that stores game-specific data
for each user, including stats, inventory, and current location.
"""

from __future__ import annotations

# pyright: reportImportCycles=false
# TYPE_CHECKING edges to user / player_* / lucidity form a directed graph for annotations only;
# runtime imports are acyclic via SQLAlchemy string relationship targets.
# pylint: disable=too-few-public-methods,too-many-lines  # Reason: SQLAlchemy models are data classes; Player aggregates stats, combat, lucidity, containers - splitting would fragment domain cohesion
import json
from datetime import UTC, datetime
from enum import IntFlag
from typing import TYPE_CHECKING, override

from sqlalchemy import BigInteger, Boolean, DateTime, ForeignKey, Integer, String, Text, event, func
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.ext.mutable import MutableDict, MutableList
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base  # ARCHITECTURE FIX Phase 3.1: Use shared Base

if TYPE_CHECKING:
    from .corruption import CorruptionAdjustmentLog, CorruptionCooldown
    from .lucidity import (
        LucidityAdjustmentLog,
        LucidityCooldown,
        LucidityExposureState,
        PlayerLucidity,
    )
    from .player_effect import PlayerEffect
    from .player_skill import PlayerSkill
    from .player_spells import PlayerSpell
    from .user import User


class PlayerFlag(IntFlag):
    """
    Bits of players.player_flags; each matches a player_flag_types row (bit_index n is 1 << n).
    """

    AUTO_FIGHT_BACK = 1 << 0


class Player(Base):
    """
    Player model for game data.

    Stores all game-specific data for a user including stats,
    inventory, current location, and experience.

    A plain table mapping: runtime code reads players as ``PlayerSnapshot`` (ADR-029 step 9e) and does not
    import this class.
    """

    __tablename__ = "players"  # pyright: ignore[reportUnannotatedClassAttribute]  # SQLAlchemy declarative convention
    __table_args__ = {"extend_existing": True}  # pyright: ignore[reportUnannotatedClassAttribute]

    # Primary key - UUID (matches user_id type for consistency)
    player_id: Mapped[str] = mapped_column(UUID(as_uuid=False), primary_key=True)

    # Foreign key to users table - use UUID to match users.id (UUID type in PostgreSQL)
    # MULTI-CHARACTER: Removed unique=True to allow multiple characters per user
    # Explicit index=True for efficient queries
    user_id: Mapped[str] = mapped_column(UUID(as_uuid=False), ForeignKey("users.id"), nullable=False, index=True)

    # Player information
    # MULTI-CHARACTER: Removed unique=True - uniqueness enforced by case-insensitive partial unique index
    # in database (idx_players_name_lower_unique_active) for active characters only
    name: Mapped[str] = mapped_column(String(length=50), nullable=False, index=True)

    # Game data stored as JSONB (migrated from TEXT in migration 006)
    # BUGFIX: Use MutableDict to track in-place mutations for proper persistence
    # As documented in "Persistence and Mutation Tracking" - Dr. Armitage, 1930
    # JSONB columns require mutation tracking to detect in-place changes
    stats: Mapped[dict[str, object]] = mapped_column(
        MutableDict.as_mutable(JSONB),
        nullable=False,
        default=lambda: {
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
        },
    )
    inventory: Mapped[str] = mapped_column(Text(), nullable=False, default="[]")

    # Location and progression
    # CRITICAL FIX: Increased from 50 to 255 to accommodate hierarchical room IDs
    # Room IDs like "earth_arkhamcity_sanitarium_room_foyer_entrance_001" are 54 characters
    current_room_id: Mapped[str] = mapped_column(
        String(length=255), nullable=False, default="earth_arkhamcity_sanitarium_room_foyer_001"
    )
    respawn_room_id: Mapped[str | None] = mapped_column(
        String(length=100), nullable=True, default="earth_arkhamcity_sanitarium_room_foyer_001"
    )  # Player's respawn location (NULL = use default)
    # Instanced rooms: when set, player is in tutorial instance; cleared on exit
    tutorial_instance_id: Mapped[str | None] = mapped_column(String(length=255), nullable=True, default=None)
    experience_points: Mapped[int] = mapped_column(Integer(), default=0, nullable=False)
    level: Mapped[int] = mapped_column(Integer(), default=1, nullable=False)

    # On/off settings, as PlayerFlag bits
    player_flags: Mapped[int] = mapped_column(Integer(), default=0, server_default="0", nullable=False)

    # Admin status
    is_admin: Mapped[int] = mapped_column(Integer(), default=0, nullable=False)

    # ARCHITECTURE FIX Phase 3.1: Relationships defined directly in model (no circular imports)
    # MULTI-CHARACTER: Changed to one-to-many relationship (uselist=True)
    # Using simple string reference - SQLAlchemy resolves via registry after all models imported
    user: Mapped[User] = relationship("User", back_populates="players", overlaps="player")
    spells: Mapped[list[PlayerSpell]] = relationship(
        "PlayerSpell", back_populates="player", cascade="all, delete-orphan"
    )
    # Effects system (ADR-019): persistent tick-based effects in player_effects table
    player_effects: Mapped[list[PlayerEffect]] = relationship(
        "PlayerEffect", back_populates="player", cascade="all, delete-orphan"
    )
    # Character creation revamp 4.3: per-character skill values
    player_skills: Mapped[list[PlayerSkill]] = relationship(
        "PlayerSkill", back_populates="player", cascade="all, delete-orphan"
    )

    # Profession - add index for queries filtering by profession
    profession_id: Mapped[int] = mapped_column(BigInteger(), default=0, nullable=False, index=True)

    # MULTI-CHARACTER: Soft deletion support
    is_deleted: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False, index=True)
    deleted_at: Mapped[datetime | None] = mapped_column(DateTime(), nullable=True)

    # Timestamps (persist naive UTC; server-side per SQLAlchemy 2.x rule)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(),
        insert_default=func.now(),  # pylint: disable=not-callable  # func.now() callable at runtime (SQLAlchemy)
        nullable=False,
    )
    last_active: Mapped[datetime] = mapped_column(
        DateTime(),
        insert_default=func.now(),  # pylint: disable=not-callable  # func.now() callable at runtime (SQLAlchemy)
        nullable=False,
    )

    @override
    def __repr__(self) -> str:
        """String representation of the player."""
        return f"<Player(player_id={self.player_id}, name={self.name}, level={self.level})>"

    lucidity: Mapped[PlayerLucidity] = relationship(
        "PlayerLucidity",
        back_populates="player",
        uselist=False,
        cascade="all, delete-orphan",
        single_parent=True,
    )

    lucidity_adjustments: Mapped[list[LucidityAdjustmentLog]] = relationship(
        "LucidityAdjustmentLog",
        back_populates="player",
        cascade="all, delete-orphan",
        order_by="desc(LucidityAdjustmentLog.created_at)",
    )

    lucidity_exposures: Mapped[list[LucidityExposureState]] = relationship(
        "LucidityExposureState",
        back_populates="player",
        cascade="all, delete-orphan",
    )

    lucidity_cooldowns: Mapped[list[LucidityCooldown]] = relationship(
        "LucidityCooldown",
        back_populates="player",
        cascade="all, delete-orphan",
    )

    corruption_adjustments: Mapped[list[CorruptionAdjustmentLog]] = relationship(
        "CorruptionAdjustmentLog",
        back_populates="player",
        cascade="all, delete-orphan",
        order_by="desc(CorruptionAdjustmentLog.created_at)",
    )

    corruption_cooldowns: Mapped[list[CorruptionCooldown]] = relationship(
        "CorruptionCooldown",
        back_populates="player",
        cascade="all, delete-orphan",
    )

    channel_preferences: Mapped[PlayerChannelPreferences | None] = relationship(
        "PlayerChannelPreferences",
        back_populates="player",
        uselist=False,
        cascade="all, delete-orphan",
        single_parent=True,
    )

    inventory_record: Mapped[PlayerInventory | None] = relationship(
        "PlayerInventory",
        back_populates="player",
        uselist=False,
        cascade="all, delete-orphan",
        single_parent=True,
    )

    exploration_records: Mapped[list[PlayerExploration]] = relationship(
        "PlayerExploration",
        back_populates="player",
        cascade="all, delete-orphan",
    )


class PlayerChannelPreferences(Base):
    """
    Player channel preferences model for Advanced Chat Channels.

    Stores player preferences for chat channels including default channel
    and muted channels list.
    """

    __tablename__ = "player_channel_preferences"  # pyright: ignore[reportUnannotatedClassAttribute]

    # Primary key - UUID to match players.player_id exactly
    # CRITICAL: Must use UUID(as_uuid=False) to match Player.player_id type
    # Both use UUID(as_uuid=False) which creates UUID column type in PostgreSQL
    # The as_uuid=False parameter only affects Python type handling (strings vs UUID objects)
    player_id: Mapped[str] = mapped_column(
        UUID(as_uuid=False),
        ForeignKey("players.player_id", ondelete="CASCADE"),
        primary_key=True,
    )
    default_channel: Mapped[str] = mapped_column(String(32), nullable=False, default="local")
    muted_channels: Mapped[list[str]] = mapped_column(MutableList.as_mutable(JSONB), nullable=False, default=list)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(UTC),
        server_default=func.current_timestamp(),  # pylint: disable=not-callable  # DDL default for non-ORM inserts
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(UTC),
        onupdate=lambda: datetime.now(UTC),
        server_default=func.current_timestamp(),  # pylint: disable=not-callable  # DDL default for non-ORM inserts
    )

    player: Mapped[Player] = relationship("Player", back_populates="channel_preferences")


class PlayerInventory(Base):
    """
    Player inventory model for persistent storage of items.

    This matches the player_inventories table in PostgreSQL.
    """

    __tablename__ = "player_inventories"  # pyright: ignore[reportUnannotatedClassAttribute]

    player_id: Mapped[str] = mapped_column(
        UUID(as_uuid=False),
        ForeignKey("players.player_id", ondelete="CASCADE"),
        primary_key=True,
    )
    inventory_json: Mapped[str] = mapped_column(Text, nullable=False, default="[]")
    equipped_json: Mapped[str] = mapped_column(Text, nullable=False, default="{}")
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(UTC),
        server_default=func.current_timestamp(),  # pylint: disable=not-callable  # DDL default for non-ORM inserts
    )

    player: Mapped[Player] = relationship("Player", back_populates="inventory_record")


class PlayerExploration(Base):
    """
    Junction table tracking which rooms each player has explored.
    """

    __tablename__ = "player_exploration"  # pyright: ignore[reportUnannotatedClassAttribute]

    id: Mapped[str] = mapped_column(
        UUID(as_uuid=False),
        primary_key=True,
        server_default=func.gen_random_uuid(),  # pylint: disable=not-callable  # DDL default for non-ORM inserts
    )
    player_id: Mapped[str] = mapped_column(
        UUID(as_uuid=False), ForeignKey("players.player_id", ondelete="CASCADE"), nullable=False
    )
    room_id: Mapped[str] = mapped_column(
        UUID(as_uuid=False), ForeignKey("rooms.id", ondelete="CASCADE"), nullable=False
    )
    explored_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),  # pylint: disable=not-callable  # DDL default for non-ORM inserts
    )

    player: Mapped[Player] = relationship("Player", back_populates="exploration_records")


# Event listener to handle legacy string stats in database
# Converts JSON strings to dicts before MutableDict coercion
# As documented in "Legacy Data Migration Patterns" - Dr. Armitage, 1931
# SQLAlchemy registers this listener via the decorator; basedpyright >= 1.40 no longer reports it as unused.
@event.listens_for(Player, "load")
def _convert_legacy_stats_string(target: Player, _context: object) -> None:
    """
    Convert legacy string stats to dict during SQLAlchemy load event.

    This handles legacy data where stats were stored as JSON strings
    instead of JSONB dicts. The conversion happens before MutableDict
    tries to coerce the value, preventing ValueError exceptions.

    Args:
        target: The Player instance being loaded
        _context: SQLAlchemy query context (unused but required by event signature)
    """
    if isinstance(target.stats, str):  # type: ignore[unreachable]  # Reason: isinstance check ensures str branch for backward compatibility, but mypy infers dict type from column definition and marks this branch as unreachable
        try:  # type: ignore[unreachable]  # Reason: try block is reachable at runtime when stats is str, but mypy infers dict type and marks this as unreachable
            # Parse JSON string to dict
            # MutableDict will automatically wrap this dict
            target.stats = json.loads(target.stats)
        except json.JSONDecodeError, TypeError:
            # If parsing fails, use default stats
            target.stats = {
                "strength": 50,
                "dexterity": 50,
                "constitution": 50,
                "intelligence": 50,
                "wisdom": 50,
                "charisma": 50,
                "occult_knowledge": 0,
                "fear": 0,
                "corruption": 0,
                "cult_affiliation": 0,
                "current_dp": 100,
                "position": "standing",
            }
