"""
Command service for MythosMUD.

This module provides the main command processing service that orchestrates
command validation, routing, and execution.
"""

# pylint: disable=too-many-lines  # Reason: CommandService is the command routing coordinator; split when a second domain appears

import traceback
from collections.abc import Awaitable, Callable, Mapping
from typing import cast

from ..alias_storage import AliasStorage
from ..constants.message_category import MessageCategory
from ..exceptions import ValidationError as MythosValidationError
from ..models.command import Command
from ..structured_logging.enhanced_logging_config import get_logger
from ..utils.command_parser import parse_command
from ..validators.security_validator import strip_ansi_codes
from .admin_commands import handle_admin_command
from .admin_global_mute_commands import handle_mute_global_command, handle_unmute_global_command
from .admin_mute_commands import (
    handle_add_admin_command,
    handle_mute_command,
    handle_mutes_command,
    handle_unmute_command,
)
from .admin_shutdown_command import handle_shutdown_command
from .admin_summon_command import handle_summon_command
from .admin_teleport_commands import handle_goto_command, handle_teleport_command
from .alias_commands import (
    handle_alias_command,
    handle_aliases_command,
    handle_unalias_command,
)
from .auto_fight_back import handle_auto_fight_back_command
from .bank_commands import handle_bank_command, handle_deposit_command, handle_withdraw_command
from .catalog_commands import handle_catalog_command
from .channel_commands import handle_channel_command
from .cleanse_command import handle_cleanse_command
from .combat import (
    handle_assist_command,
    handle_attack_command,
    handle_flee_command,
    handle_kick_command,
    handle_protect_command,
    handle_punch_command,
    handle_strike_command,
    handle_taunt_command,
)
from .command_quest_activity import record_command_activity
from .command_results import command_error
from .communication_commands import (
    handle_global_command,
    handle_local_command,
    handle_me_command,
    handle_pose_command,
    handle_reply_command,
    handle_say_command,
    handle_system_command,
    handle_whisper_command,
)
from .exploration_commands import handle_go_command, handle_look_command
from .follow_commands import (
    handle_follow_command,
    handle_following_command,
    handle_unfollow_command,
)
from .inventory_commands import (
    handle_drop_command,
    handle_equip_command,
    handle_get_command,
    handle_inventory_command,
    handle_pickup_command,
    handle_put_command,
    handle_unequip_command,
    handle_use_command,
)
from .magic_commands import (
    handle_cast_command,
    handle_learn_command,
    handle_spell_command,
    handle_spells_command,
    handle_stop_command,
)
from .npc_admin_commands import handle_npc_command
from .party_commands import handle_party_command
from .position_commands import handle_lie_command, handle_sit_command, handle_stand_command
from .quest_commands import handle_journal_command, handle_quest_command
from .read_command import handle_read_command
from .rescue_commands import handle_ground_command
from .rest_command import handle_rest_command
from .skills_commands import handle_skills_command
from .system_commands import handle_help_command
from .talk_command import handle_talk_command
from .teach_command import handle_teach_command
from .utility_commands import (
    handle_emote_command,
    handle_logout_command,
    handle_quit_command,
    handle_status_command,
    handle_time_command,
    handle_who_command,
    handle_whoami_command,
)

logger = get_logger(__name__)

# Type alias for command handler functions
# Mapping (not dict) for returns: handlers often return dict[str, str]; dict values are invariant
CommandHandler = Callable[
    [dict[str, object], dict[str, object], object, AliasStorage | None, str],
    Awaitable[Mapping[str, object]],
]

# Module-level registry keeps CommandService.__init__ under Lizard NLOC limits.
_COMMAND_HANDLERS: dict[str, CommandHandler] = {
    # System commands
    "help": handle_help_command,
    # Alias commands
    "alias": handle_alias_command,
    "aliases": handle_aliases_command,
    "unalias": handle_unalias_command,
    # Exploration commands
    "look": handle_look_command,
    "go": handle_go_command,
    "follow": handle_follow_command,
    "unfollow": handle_unfollow_command,
    "following": handle_following_command,
    "party": handle_party_command,
    "read": handle_read_command,
    # Communication commands
    "say": handle_say_command,
    "me": handle_me_command,
    "pose": handle_pose_command,
    "local": handle_local_command,
    "l": handle_local_command,  # Alias for local
    "global": handle_global_command,
    "g": handle_global_command,  # Alias for global
    "system": handle_system_command,
    "whisper": handle_whisper_command,
    "reply": handle_reply_command,
    "emote": handle_emote_command,
    "channel": handle_channel_command,
    # Administrative commands
    "mute": handle_mute_command,
    "unmute": handle_unmute_command,
    "mute_global": handle_mute_global_command,
    "unmute_global": handle_unmute_global_command,
    "add_admin": handle_add_admin_command,
    "admin": handle_admin_command,
    "mutes": handle_mutes_command,
    "summon": handle_summon_command,
    # Admin teleport commands (confirmation removed for immediate execution)
    "teleport": handle_teleport_command,
    "goto": handle_goto_command,
    # Admin server management commands
    "shutdown": handle_shutdown_command,
    # Utility commands
    "who": handle_who_command,
    "whoami": handle_whoami_command,
    "quit": cast(CommandHandler, handle_quit_command),
    "logout": cast(CommandHandler, handle_logout_command),
    "status": handle_status_command,
    "time": handle_time_command,
    "skills": handle_skills_command,
    "catalog": handle_catalog_command,
    "journal": handle_journal_command,
    "quests": handle_journal_command,
    "quest": handle_quest_command,
    "talk": handle_talk_command,
    "inventory": cast(CommandHandler, handle_inventory_command),
    # Magic commands
    "cast": handle_cast_command,
    "spells": handle_spells_command,
    "spell": handle_spell_command,
    "learn": handle_learn_command,
    "stop": handle_stop_command,
    "teach": handle_teach_command,
    "pickup": cast(CommandHandler, handle_pickup_command),
    "drop": cast(CommandHandler, handle_drop_command),
    "put": cast(CommandHandler, handle_put_command),
    "get": cast(CommandHandler, handle_get_command),
    "bank": cast(CommandHandler, handle_bank_command),
    "deposit": cast(CommandHandler, handle_deposit_command),
    "withdraw": cast(CommandHandler, handle_withdraw_command),
    "equip": cast(CommandHandler, handle_equip_command),
    "unequip": cast(CommandHandler, handle_unequip_command),
    "use": cast(CommandHandler, handle_use_command),
    # Position commands
    "sit": cast(CommandHandler, handle_sit_command),
    "stand": cast(CommandHandler, handle_stand_command),
    "lie": cast(CommandHandler, handle_lie_command),
    "rest": handle_rest_command,
    # NPC Admin commands
    "npc": handle_npc_command,
    # Combat commands
    "attack": handle_attack_command,
    "punch": handle_punch_command,
    "kick": handle_kick_command,
    "strike": handle_strike_command,
    "flee": handle_flee_command,
    "taunt": handle_taunt_command,
    "assist": handle_assist_command,
    "protect": handle_protect_command,
    "autofightback": handle_auto_fight_back_command,
    # corruption recovery rite
    "cleanse": handle_cleanse_command,
    "ground": handle_ground_command,
    # NOTE: pray, meditate, group_solace, therapy, debrief are
    # intentionally NOT registered here. See lucidity_recovery_commands.py
    # and debrief_command.py module docstrings (#813) for why.
}


async def _record_quest_activity(command: str, player_name: str, request: object, result: dict[str, object]) -> None:
    """Count a command that did not fail toward cmd_<name> quest goals (see command_quest_activity)."""
    if result.get("category") != MessageCategory.SYSTEM_ERROR:
        await record_command_activity(command, player_name, request)


class CommandService:
    """
    Main command processing service for MythosMUD.

    This service handles command validation, routing, and execution
    with proper error handling and logging.
    """

    def __init__(self) -> None:
        """Initialize the command service."""
        # Copy so register_command_handler / unregister do not mutate the module registry.
        self.command_handlers: dict[str, CommandHandler] = dict(_COMMAND_HANDLERS)

    async def process_validated_command(  # pylint: disable=too-many-arguments,too-many-positional-arguments  # Reason: Command processing requires many parameters for context and routing
        self,
        command_data: dict[str, object],
        current_user: dict[str, object],
        request: object,
        alias_storage: AliasStorage | None,
        player_name: str,
    ) -> dict[str, object]:
        """
        Process a validated command with routing.

        Args:
            command_data: The validated command data dictionary
            current_user: Current user information
            request: FastAPI request object
            alias_storage: Alias storage instance
            player_name: Player name for logging

        Returns:
            dict: Command result with 'result' key
        """
        logger.debug("Processing validated command", player=player_name, command_data=command_data)

        command_type_obj: object = command_data.get("command_type")
        if not isinstance(command_type_obj, str) or not command_type_obj:
            logger.error("No command type in validated command data", player=player_name, command_data=command_data)
            return {**command_error("Invalid command format")}
        command_type = command_type_obj

        # Get the appropriate handler
        handler: CommandHandler | None = self.command_handlers.get(command_type)
        if not handler:
            logger.error("No handler found for command type", player=player_name, command_type=command_type)
            return {**command_error(f"Unknown command: {command_type}")}

        try:
            # Call handler with command_data (standardized format)
            # At this point handler is guaranteed to be CommandHandler (not None) due to check above
            logger.debug("DEBUG: About to call handler", handler=handler, command_data=command_data)
            result = await handler(command_data, current_user, request, alias_storage, player_name)
            logger.debug(
                "Command processed successfully with command_data", player=player_name, command_type=command_type
            )
            await _record_quest_activity(command_type, player_name, request, dict(result))
            return dict(result)
        except (ValueError, TypeError, AttributeError, KeyError, RuntimeError, MythosValidationError) as e:
            # Format exception traceback and sanitize ANSI codes for Windows compatibility
            try:
                exc_traceback = traceback.format_exc()
                # Strip ANSI codes to prevent UnicodeEncodeError on Windows console
                sanitized_traceback = strip_ansi_codes(exc_traceback)
                logger.error(
                    "Error in command handler",
                    player=player_name,
                    command_type=command_type,
                    command_data=command_data,
                    handler_function=str(handler),
                    error_type=type(e).__name__,
                    error_message=str(e),
                    traceback=sanitized_traceback,
                )
            except (ValueError, TypeError, AttributeError, KeyError, RuntimeError) as log_error:
                # If logging itself fails, use a minimal safe log
                try:
                    logger.error(
                        "Error in command handler (logging error occurred)",
                        player=player_name,
                        command_type=command_type,
                        error=str(e)[:200],  # Truncate to avoid encoding issues
                        log_error=str(log_error)[:200],
                    )
                except ValueError, TypeError, AttributeError, KeyError, RuntimeError:  # pylint: disable=broad-exception-caught  # noqa: B904                    # Last resort: silent failure to prevent test crashes
                    # Using broad exception catch as this is defensive code to prevent cascading failures
                    pass
            return {**command_error(f"Error processing {command_type} command: {str(e)}")}

    def _parse_command_string(
        self, command: str, player_name: str
    ) -> tuple[Command, str, list[object]] | dict[str, object]:
        """
        Parse and validate command string.

        Returns:
            tuple of (parsed_command, cmd, args) on success, or error dict on failure
        """
        try:
            parsed_command = parse_command(command)
            cmd = parsed_command.command_type.value
            raw_args: object = getattr(parsed_command, "args", [])
            args: list[object] = cast(list[object], raw_args) if isinstance(raw_args, list) else []

            # CRITICAL: For commands with subcommands (admin, npc), reconstruct args array
            # to include subcommand as first element for backward compatibility with handlers
            # getattr: parse_command returns a union; LookCommand etc. have no subcommand field
            subcommand: object = getattr(parsed_command, "subcommand", None)
            if subcommand:
                args = [subcommand, *args]

            logger.debug("Command parsed successfully", player=player_name, command=cmd, args=args)
            return (parsed_command, cmd, args)
        except MythosValidationError as e:
            logger.info("Command validation failed", error=str(e))
            return {**command_error(str(e))}
        except (ValueError, TypeError, AttributeError, KeyError, RuntimeError) as e:
            logger.error("Unexpected error during command parsing", error=str(e))
            return {**command_error(f"Error processing command: {str(e)}")}

    def _prepare_command_data(
        self, parsed_command: Command, cmd: str, args: list[object], player_name: str
    ) -> dict[str, object]:
        """
        Prepare command_data dictionary by merging parsed command fields.

        Returns:
            dict: Prepared command_data dictionary
        """
        command_data: dict[str, object] = {
            "command_type": cmd,
            "args": args,
            "target_player": args[0] if args else None,
            "parsed_command": parsed_command,
        }

        parsed_fields = self._extract_parsed_fields(parsed_command, cmd, player_name, command_data)
        command_data.update(parsed_fields)
        logger.debug(
            "Command data after merge",
            player=player_name,
            command_type=cmd,
            command_data_keys=list(command_data.keys()),
            command_data=command_data,
        )
        return command_data

    def _fallback_parsed_fields(self, parsed_command: Command, command_data: dict[str, object]) -> dict[str, object]:
        """Extract non-private, non-callable attributes from parsed_command, excluding keys already in command_data."""
        fields: dict[str, object] = {}
        for key in dir(parsed_command):
            if key.startswith("_") or key in command_data:
                continue
            attr: object = cast(object, getattr(parsed_command, key))
            if callable(attr):
                continue
            fields[key] = attr
        return fields

    def _extract_parsed_fields(
        self, parsed_command: Command, cmd: str, player_name: str, command_data: dict[str, object]
    ) -> dict[str, object]:
        """
        Extract fields from parsed_command using model_dump or fallback method.

        Returns:
            dict: Extracted fields
        """
        try:
            self._log_parsed_command_inspection(parsed_command, cmd, player_name)
            parsed_fields = cast(dict[str, object], parsed_command.model_dump())
            self._log_model_dump_result(parsed_fields, cmd, player_name)
            parsed_fields = {k: v for k, v in parsed_fields.items() if v is not None}
            logger.info(
                "DEBUG: parsed_fields after filtering None",
                player=player_name,
                command_type=cmd,
                parsed_fields_keys=list(parsed_fields.keys()),
                parsed_fields=parsed_fields,
            )
            return parsed_fields
        except AttributeError as e:
            logger.error(
                "ERROR: AttributeError during model_dump",
                player=player_name,
                command_type=cmd,
                error=str(e),
                error_type=type(e).__name__,
            )
            return self._fallback_parsed_fields(parsed_command, command_data)
        except (ValueError, TypeError, KeyError, RuntimeError) as e:
            logger.error(
                "ERROR: Exception during model_dump",
                player=player_name,
                command_type=cmd,
                error=str(e),
                error_type=type(e).__name__,
            )
            raise

    def _log_parsed_command_inspection(self, parsed_command: Command, cmd: str, player_name: str) -> None:
        """Log parsed command object inspection details."""
        logger.debug(
            "Parsed command object inspection",
            player=player_name,
            command_type=cmd,
            parsed_command_type=type(parsed_command).__name__,
            parsed_command_module=type(parsed_command).__module__,
            has_item=hasattr(parsed_command, "item"),
            has_container=hasattr(parsed_command, "container"),
        )

        if hasattr(parsed_command, "item"):
            item_value: object = getattr(parsed_command, "item", None)
            logger.debug(
                "Parsed command item value",
                player=player_name,
                command_type=cmd,
                item_value=item_value,
                item_type=type(item_value).__name__,
            )
        if hasattr(parsed_command, "container"):
            container_value: object = getattr(parsed_command, "container", None)
            logger.debug(
                "Parsed command container value",
                player=player_name,
                command_type=cmd,
                container_value=container_value,
                container_type=type(container_value).__name__,
            )

        # Use model_dump() to get all serialized fields without triggering deprecation warnings
        # This avoids accessing deprecated model_computed_fields and model_fields attributes
        # that would be triggered by dir() or direct attribute access
        all_attrs = cast(dict[str, object], parsed_command.model_dump())
        logger.debug(
            "Parsed command all attributes",
            player=player_name,
            command_type=cmd,
            all_attrs_keys=list(all_attrs.keys()),
            all_attrs=all_attrs,
        )

    def _log_model_dump_result(self, parsed_fields: dict[str, object], cmd: str, player_name: str) -> None:
        """Log model_dump result details."""
        logger.debug(
            "Model dump result",
            player=player_name,
            command_type=cmd,
            parsed_fields_keys=list(parsed_fields.keys()),
            parsed_fields=parsed_fields,
            has_item_in_result="item" in parsed_fields,
            has_container_in_result="container" in parsed_fields,
        )

    async def _execute_command_handler(  # pylint: disable=too-many-arguments,too-many-positional-arguments  # Reason: Command execution requires many parameters for context and handler invocation
        self,
        handler: CommandHandler,
        command_data: dict[str, object],
        current_user: dict[str, object],
        request: object,
        alias_storage: AliasStorage | None,
        player_name: str,
        cmd: str,
    ) -> dict[str, object]:
        """
        Execute command handler with error handling.

        Returns:
            dict: Command result
        """
        try:
            result = await handler(command_data, current_user, request, alias_storage, player_name)
            logger.debug("Command processed successfully with command_data", player=player_name, command=cmd)
            await _record_quest_activity(cmd, player_name, request, dict(result))
            return dict(result)
        except (ValueError, TypeError, AttributeError, KeyError, RuntimeError, MythosValidationError) as e:
            logger.error(
                "Command processing error",
                player=player_name,
                command=cmd,
                command_data=command_data,
                handler_function=str(handler),
                error_type=type(e).__name__,
                error_message=str(e),
                exc_info=True,
            )
            return {**command_error(f"Error processing command: {str(e)}")}

    async def process_command(  # pylint: disable=too-many-arguments,too-many-positional-arguments  # Reason: Command processing requires many parameters for context and routing
        self,
        command: str,
        current_user: dict[str, object],
        request: object,
        alias_storage: AliasStorage | None,
        player_name: str,
    ) -> dict[str, object]:
        """
        Process a command with full validation and routing.

        Args:
            command: The raw command string
            current_user: Current user information
            request: FastAPI request object
            alias_storage: Alias storage instance
            player_name: Player name for logging

        Returns:
            dict: Command result with 'result' key
        """
        logger.debug("Processing command", player=player_name, command=command)

        # Step 1: Parse and validate command
        parse_result = self._parse_command_string(command, player_name)
        if isinstance(parse_result, dict):
            return dict(parse_result)  # Error result
        parsed_command, cmd, args = parse_result

        # Step 2: Route to appropriate handler
        if cmd not in self.command_handlers:
            logger.info("Unknown command", command=cmd)
            return {**command_error(f"Unknown command: {cmd}. Use 'help' for available commands.")}

        handler: CommandHandler = self.command_handlers[cmd]
        command_data = self._prepare_command_data(parsed_command, cmd, args, player_name)
        return await self._execute_command_handler(
            handler, command_data, current_user, request, alias_storage, player_name, cmd
        )

    def get_available_commands(self) -> list[str]:
        """Get list of available commands."""
        return list(self.command_handlers.keys())

    def register_command_handler(self, command: str, handler: CommandHandler) -> None:
        """
        Register a new command handler.

        Args:
            command: Command name
            handler: Handler function
        """
        self.command_handlers[command] = handler
        logger.info("Command handler registered", command=command)

    def unregister_command_handler(self, command: str) -> None:
        """
        Unregister a command handler.

        Args:
            command: Command name to unregister
        """
        if command in self.command_handlers:
            del self.command_handlers[command]
            logger.info("Command handler unregistered", command=command)
