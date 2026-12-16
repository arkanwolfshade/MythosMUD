"""
Command models for MythosMUD using Pydantic for validation.

This module provides type-safe command models with comprehensive validation
to prevent command injection and ensure data integrity.

This module re-exports all command models from specialized submodules to maintain
backward compatibility while keeping the codebase organized.
"""

# Import base classes and enums
# Import admin commands
from .command_admin import GotoCommand, NPCCommand, ShutdownCommand, SummonCommand, TeleportCommand

# Import alias commands
from .command_alias import AliasCommand, AliasesCommand, UnaliasCommand
from .command_base import BaseCommand, CommandType, Direction

# Import channel commands
from .command_channel import ChannelCommand

# Import combat commands
from .command_combat import (
    AssistCommand,
    AttackCommand,
    AutoFightBackCommand,
    FleeCommand,
    KickCommand,
    ProtectCommand,
    PunchCommand,
    StrikeCommand,
    TauntCommand,
)

# Import communication commands
from .command_communication import (
    EmoteCommand,
    GlobalCommand,
    LocalCommand,
    MeCommand,
    PoseCommand,
    ReplyCommand,
    SayCommand,
    SystemCommand,
    WhisperCommand,
)

# Import exploration commands
from .command_exploration import GoCommand, LookCommand

# Import follow commands
from .command_follow import FollowCommand, FollowingCommand, UnfollowCommand

# Import inventory commands
from .command_inventory import (
    BankCommand,
    DepositCommand,
    DropCommand,
    EquipCommand,
    GetCommand,
    InventoryCommand,
    PickupCommand,
    PutCommand,
    ReadCommand,
    UnequipCommand,
    UseCommand,
    WithdrawCommand,
)

# Import magic commands
from .command_magic import CastCommand, LearnCommand, SpellCommand, SpellsCommand, StopCommand, TeachCommand

# Import moderation commands
from .command_moderation import (
    AddAdminCommand,
    AdminCommand,
    MuteCommand,
    MuteGlobalCommand,
    MutesCommand,
    UnmuteCommand,
    UnmuteGlobalCommand,
)

# Import party command
from .command_party import PartyCommand

# Import player state commands
from .command_player_state import (
    CleanseCommand,
    GroundCommand,
    LieCommand,
    LogoutCommand,
    QuitCommand,
    RestCommand,
    SitCommand,
    StandCommand,
)

# Import utility commands
from .command_utility import (
    CatalogCommand,
    HelpCommand,
    JournalCommand,
    QuestCommand,
    QuestsCommand,
    SkillsCommand,
    StatusCommand,
    TalkCommand,
    TimeCommand,
    WhoamiCommand,
    WhoCommand,
)

# Re-export all imports for backward compatibility
__all__ = [
    # Base classes and enums
    "BaseCommand",
    "CommandType",
    "Direction",
    # Channel commands
    "ChannelCommand",
    # Communication commands
    "SayCommand",
    "LocalCommand",
    "GlobalCommand",
    "SystemCommand",
    "EmoteCommand",
    "MeCommand",
    "PoseCommand",
    "WhisperCommand",
    "ReplyCommand",
    # Exploration commands
    "LookCommand",
    "GoCommand",
    # Follow commands
    "FollowCommand",
    "UnfollowCommand",
    "FollowingCommand",
    # Party command
    "PartyCommand",
    # Alias commands
    "AliasCommand",
    "AliasesCommand",
    "UnaliasCommand",
    # Moderation commands
    "MuteCommand",
    "UnmuteCommand",
    "MuteGlobalCommand",
    "UnmuteGlobalCommand",
    "AddAdminCommand",
    "MutesCommand",
    "AdminCommand",
    # Admin commands
    "NPCCommand",
    "SummonCommand",
    "TeleportCommand",
    "GotoCommand",
    # Utility commands
    "WhoCommand",
    "StatusCommand",
    "TimeCommand",
    "WhoamiCommand",
    "SkillsCommand",
    "CatalogCommand",
    "JournalCommand",
    "QuestsCommand",
    "QuestCommand",
    "TalkCommand",
    "HelpCommand",
    # Inventory commands
    "InventoryCommand",
    "PickupCommand",
    "DropCommand",
    "PutCommand",
    "GetCommand",
    "BankCommand",
    "DepositCommand",
    "WithdrawCommand",
    "EquipCommand",
    "UnequipCommand",
    "UseCommand",
    "ReadCommand",
    # Player state commands
    "QuitCommand",
    "LogoutCommand",
    "SitCommand",
    "StandCommand",
    "LieCommand",
    "RestCommand",
    "GroundCommand",
    "CleanseCommand",
    # System commands
    "ShutdownCommand",
    # Combat commands
    "AttackCommand",
    "FleeCommand",
    "PunchCommand",
    "KickCommand",
    "StrikeCommand",
    "TauntCommand",
    "AssistCommand",
    "ProtectCommand",
    "AutoFightBackCommand",
    # Magic commands
    "CastCommand",
    "SpellCommand",
    "SpellsCommand",
    "LearnCommand",
    "StopCommand",
    "TeachCommand",
    # Union type
    "Command",
]

# Union type for all commands
Command = (
    LookCommand
    | GoCommand
    | FollowCommand
    | UnfollowCommand
    | FollowingCommand
    | PartyCommand
    | SayCommand
    | LocalCommand
    | GlobalCommand
    | SystemCommand
    | EmoteCommand
    | MeCommand
    | PoseCommand
    | AliasCommand
    | AliasesCommand
    | UnaliasCommand
    | HelpCommand
    | MuteCommand
    | UnmuteCommand
    | MuteGlobalCommand
    | UnmuteGlobalCommand
    | AddAdminCommand
    | MutesCommand
    | TeleportCommand
    | GotoCommand
    | WhoCommand
    | StatusCommand
    | SkillsCommand
    | CatalogCommand
    | JournalCommand
    | QuestsCommand
    | QuestCommand
    | TalkCommand
    | InventoryCommand
    | PickupCommand
    | DropCommand
    | PutCommand
    | GetCommand
    | BankCommand
    | DepositCommand
    | WithdrawCommand
    | EquipCommand
    | UnequipCommand
    | UseCommand
    | ReadCommand
    | QuitCommand
    | LogoutCommand
    | SitCommand
    | StandCommand
    | LieCommand
    | RestCommand
    | GroundCommand
    | CleanseCommand
    | ShutdownCommand
    | ChannelCommand
    | WhisperCommand
    | ReplyCommand
    | AttackCommand
    | FleeCommand
    | PunchCommand
    | KickCommand
    | StrikeCommand
    | CastCommand
    | SpellCommand
    | SpellsCommand
    | LearnCommand
    | StopCommand
    | TeachCommand
    | AdminCommand
    | NPCCommand
    | SummonCommand
    | TimeCommand
    | WhoamiCommand
)
