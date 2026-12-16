"""
Game-specific configuration model.
"""

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class GameConfig(BaseSettings):
    """Game-specific configuration."""

    default_player_room: str = Field(
        default="earth_arkhamcity_sanitarium_room_foyer_001",
        description="Default starting room for E2E tests and new players",
    )
    max_connections_per_player: int = Field(default=3, description="Max simultaneous connections per player")
    rate_limit_window: int = Field(default=60, description="Rate limit window in seconds")
    rate_limit_max_requests: int = Field(default=100, description="Max requests per window")
    max_command_length: int = Field(default=1000, description="Maximum command length")
    max_alias_depth: int = Field(default=10, description="Maximum alias expansion depth")
    max_alias_length: int = Field(default=500, description="Maximum alias command length")
    max_aliases_per_player: int = Field(default=50, description="Maximum aliases per player")
    motd_file: str = Field(default="data/motd.html", description="Message of the day file")

    # Game mechanics
    dp_regen_rate: int = Field(default=1, description="Determination regeneration rate")
    combat_tick_interval: int = Field(
        default=10, description="Combat round interval in seconds (100 ticks = 10 seconds)"
    )
    server_tick_rate: float = Field(default=0.1, gt=0, description="Server tick rate in seconds (100ms default)")
    weather_update_interval: int = Field(default=300, description="Weather update interval in seconds")
    save_interval: int = Field(
        default=2, ge=1, description="Seconds between lazy player-registry flushes (DP, MP, XP, ...; ADR-029)"
    )
    player_registry_flush_concurrency: int = Field(
        default=4, ge=1, description="Player transactions a lazy registry flush may run at once (ADR-029)"
    )
    # Above 0 since ADR-029 step 8d: every writer of a part is a registry unit. A writer that bypassed the registry
    # would be missed by a kept copy, which is why this was 0 during the migration.
    player_registry_idle_ttl_seconds: float = Field(
        default=60.0,
        ge=0,
        description="Seconds an unpinned, clean player stays in the registry after use; 0 drops it as each unit ends",
    )
    player_registry_failure_alert_after: int = Field(
        default=5, ge=1, description="Consecutive failed flushes of one player before it is reported (ADR-029)"
    )

    # Disconnect/login/rest grace periods (#297)
    disconnect_grace_period_seconds: float = Field(
        default=30.0, description="Unintentional-disconnect zombie window before despawn, in seconds"
    )
    login_grace_period_seconds: float = Field(default=10.0, description="Post-login damage immunity window, in seconds")
    rest_countdown_seconds: float = Field(
        default=10.0, description="/rest command countdown before disconnect outside a rest location, in seconds"
    )
    ground_channel_seconds: float = Field(
        default=10.0,
        description="/ground ritual channel time before a catatonic target is stabilised, in seconds (#713)",
    )
    catatonia_decay_interval_seconds: float = Field(
        default=2.0,
        description="Seconds per LCD a catatonic player loses on the way from 0 to -10 (delirium), ~20 s by default (#1148)",
    )

    # Combat system configuration
    combat_enabled: bool = Field(default=True, description="Enable/disable combat system")
    combat_timeout_seconds: int = Field(default=180, description="Combat timeout in seconds")
    combat_xp_multiplier: float = Field(default=1.0, description="XP multiplier for combat rewards")
    combat_logging_enabled: bool = Field(default=True, description="Enable combat audit logging")
    combat_monitoring_enabled: bool = Field(default=True, description="Enable combat monitoring and alerting")
    combat_alert_threshold: int = Field(default=5, description="Alert threshold for combat events")
    combat_performance_threshold: int = Field(default=1000, description="Performance threshold in milliseconds")
    combat_error_threshold: int = Field(default=3, description="Error threshold for combat failures")

    # Combat damage configuration
    basic_unarmed_damage: int = Field(default=10, description="Base damage for unarmed melee attacks")

    # Hit resolution (#992, ADR-016 addendum)
    combat_hit_rolls_enabled: bool = Field(
        default=True, description="Opposed attack/defence roll on every swing; off means every swing lands (e2e)"
    )
    npc_default_attack_skill: int = Field(
        default=50, ge=0, le=100, description="Attack skill of an NPC whose attack has no skill_pct (#992)"
    )
    aggro_defense_threat: float = Field(
        default=5.0, ge=0.0, description="Flat threat a player earns by dodging or fighting back a swing (#992)"
    )

    # Aggro/threat (ADR-016)
    aggro_stability_margin: float = Field(
        default=0.10, description="Threat must exceed current target by this fraction to switch (0.10 = 10%)"
    )
    aggro_healing_threat_factor: float = Field(
        default=0.5, description="Healing threat as fraction of heal amount (0.5 = 50%)"
    )
    aggro_damage_threat_multiplier: float = Field(
        default=1.0, description="Damage threat multiplier (tanks may use >1.0 later)"
    )
    aggro_utility_threat: float = Field(
        default=5.0,
        description="Flat threat a buff or debuff adds (#833); about one heal's worth, so support can pull without damage",
    )
    aggro_guarding_threat_multiplier: float = Field(
        default=1.5,
        ge=1.0,
        description="Damage-threat multiplier while a player is covering an ally with Protect (#991); the tank multiplier",
    )
    aggro_protect_threat_share: float = Field(
        default=0.5,
        ge=0.0,
        le=1.0,
        description="Fraction of the ally's threat on each NPC a successful Protect hands to the protector (#991)",
    )
    protect_cover_rounds: int = Field(
        default=1,
        ge=1,
        description="Rounds a Regular Protect covers the ally after the round it resolves in; Hard/Extreme add one (#991)",
    )

    # Hallucination system (#714)
    hallucination_rng_seed: int | None = Field(
        default=None,
        description="Deterministic seed for hallucination RNG (test-only; unset uses system randomness)",
    )

    @field_validator("max_connections_per_player")
    @classmethod
    def validate_max_connections(cls, v: int) -> int:
        """Validate max connections is reasonable."""
        if v < 1 or v > 10:
            raise ValueError("Max connections per player must be between 1 and 10")
        return v

    @field_validator(
        "disconnect_grace_period_seconds",
        "login_grace_period_seconds",
        "rest_countdown_seconds",
        "ground_channel_seconds",
        "catatonia_decay_interval_seconds",
    )
    @classmethod
    def validate_grace_period_seconds(cls, v: float) -> float:
        """Validate grace/countdown periods are positive and sane (a zero or negative value
        would silently disable the corresponding feature)."""
        if not 1.0 <= v <= 600.0:
            raise ValueError("Grace/countdown period must be between 1 and 600 seconds")
        return v

    @field_validator("combat_tick_interval")
    @classmethod
    def validate_combat_tick_interval(cls, v: int) -> int:
        """Validate combat tick interval."""
        if not 1 <= v <= 60:
            raise ValueError("Combat tick interval must be between 1 and 60 seconds")
        return v

    @field_validator("combat_timeout_seconds")
    @classmethod
    def validate_combat_timeout(cls, v: int) -> int:
        """Validate combat timeout."""
        if not 60 <= v <= 1800:
            raise ValueError("Combat timeout must be between 60 and 1800 seconds")
        return v

    @field_validator("combat_xp_multiplier")
    @classmethod
    def validate_combat_xp_multiplier(cls, v: float) -> float:
        """Validate combat XP multiplier."""
        if not 1.0 <= v <= 5.0:
            raise ValueError("XP multiplier must be between 1.0 and 5.0")
        return v

    @field_validator("combat_alert_threshold")
    @classmethod
    def validate_combat_alert_threshold(cls, v: int) -> int:
        """Validate combat alert threshold."""
        if not 1 <= v <= 100:
            raise ValueError("Alert threshold must be between 1 and 100")
        return v

    @field_validator("combat_performance_threshold")
    @classmethod
    def validate_combat_performance_threshold(cls, v: int) -> int:
        """Validate combat performance threshold."""
        if not 100 <= v <= 5000:
            raise ValueError("Performance threshold must be between 100 and 5000 milliseconds")
        return v

    @field_validator("combat_error_threshold")
    @classmethod
    def validate_combat_error_threshold(cls, v: int) -> int:
        """Validate combat error threshold."""
        if not 1 <= v <= 50:
            raise ValueError("Error threshold must be between 1 and 50")
        return v

    model_config = SettingsConfigDict(env_prefix="GAME_", case_sensitive=False, extra="ignore")
