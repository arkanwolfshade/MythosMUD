"""
Melee hit resolution (#992): the Call of Cthulhu 7e opposed roll behind every swing.

The attacker rolls its attack skill; the defender answers with Dodge or Fight Back. A failed attack misses. Otherwise
the higher success grade wins, and a tie goes to a dodger but against a fighter-back. See the ADR-016 addendum.
"""

# pyright: reportImportCycles=false
# Reason: weapons and the turn-action helpers reach the app container, which reaches combat_service again. Those are
# annotation and function-local imports on that side; the runtime import graph has no cycle.

from __future__ import annotations

import random
from collections.abc import Mapping
from enum import Enum
from typing import TYPE_CHECKING

from server.config import get_config
from server.game.npcs.attack_damage import first_attack, resolve_npc_attack_damage
from server.game.skill_service import SuccessLevel, grade_d100
from server.models.combat import CombatInstance, CombatParticipant, CombatParticipantType, CombatResult
from server.models.player import PlayerFlag
from server.services.aggro_threat import add_utility_threat
from server.structured_logging.enhanced_logging_config import get_logger

if TYPE_CHECKING:
    from server.game.skill_service import SkillService
    from server.models.player_snapshot import PlayerSnapshot
    from server.services.combat_service import CombatService

logger = get_logger(__name__)

FIGHTING = "fighting"
FIREARMS = "firearms"
DODGE = "dodge"
# Used only when a character has no stored row for the skill (catalog base values).
_PLAYER_SKILL_FALLBACK: dict[str, int] = {FIGHTING: 25, FIREARMS: 0}

_RANK: dict[SuccessLevel, int] = {
    SuccessLevel.FUMBLE: 0,
    SuccessLevel.FAILURE: 1,
    SuccessLevel.REGULAR: 2,
    SuccessLevel.HARD: 3,
    SuccessLevel.EXTREME: 4,
}


class HitOutcome(Enum):
    """What one melee swing did."""

    HIT = "hit"
    MISS = "miss"
    DODGED = "dodged"
    FOUGHT_BACK = "fought_back"


def resolve_opposed(attack: SuccessLevel, defense: SuccessLevel | None, fight_back: bool) -> HitOutcome:
    """Compare the two grades. ``defense`` is None when the defender cannot respond."""
    if not attack.is_success:
        return HitOutcome.MISS
    if defense is None or not defense.is_success:
        return HitOutcome.HIT
    if fight_back:
        return HitOutcome.FOUGHT_BACK if _RANK[defense] > _RANK[attack] else HitOutcome.HIT
    return HitOutcome.DODGED if _RANK[defense] >= _RANK[attack] else HitOutcome.HIT


def _roll(value: int) -> SuccessLevel:
    return grade_d100(random.randint(1, 100), value)  # nosec B311  # game skill check, not crypto


def _npc_attack(npc: CombatParticipant) -> tuple[int, bool]:
    """(attack skill, is a firearm) from the NPC's first attack entry, the same one its damage comes from."""
    attack: Mapping[str, object] = first_attack(npc.npc_base_stats or {}) or {}
    skill_pct = attack.get("skill_pct")
    value = skill_pct if isinstance(skill_pct, int) else get_config().game.npc_default_attack_skill
    return value, str(attack.get("skill") or "").startswith(FIREARMS)


def _npc_dodge(npc: CombatParticipant) -> int:
    dexterity = (npc.npc_base_stats or {}).get("dexterity")
    return dexterity // 2 if isinstance(dexterity, int) else 0


async def _load_player(participant: CombatParticipant) -> PlayerSnapshot | None:
    from server.services.combat_turn_participant_actions import get_combat_container_services

    _, _, persistence = get_combat_container_services(get_config())
    if persistence is None:
        return None
    return await persistence.get_player_by_id(participant.participant_id)


async def _attack_roll(skills: SkillService, attacker: CombatParticipant) -> tuple[SuccessLevel, bool]:
    """(grade of the attack roll, whether it is a firearm)."""
    if attacker.participant_type != CombatParticipantType.PLAYER:
        value, firearm = _npc_attack(attacker)
        return _roll(value), firearm
    from server.services.combat_turn_participant_actions import player_weapon_skill

    key = player_weapon_skill(await _load_player(attacker), get_config())
    level = await skills.roll_skill_by_key(attacker.participant_id, key, _PLAYER_SKILL_FALLBACK[key])
    return level, key == FIREARMS


async def _defense_roll(
    skills: SkillService, defender: CombatParticipant, firearm: bool
) -> tuple[SuccessLevel | None, bool]:
    """(grade of the defence roll or None if it cannot defend, whether the defender fought back)."""
    if not defender.can_act_in_combat():
        return None, False
    if defender.participant_type != CombatParticipantType.PLAYER:
        dodge = _npc_dodge(defender)
        fight, _ = _npc_attack(defender)
        fight_back = not firearm and fight > dodge
        return _roll(fight if fight_back else dodge), fight_back
    player = await _load_player(defender)
    flags = player.player_flags if player else 0
    fight_back = not firearm and bool(flags & PlayerFlag.AUTO_FIGHT_BACK)
    key, fallback = (FIGHTING, _PLAYER_SKILL_FALLBACK[FIGHTING]) if fight_back else (DODGE, defender.dexterity // 2)
    return await skills.roll_skill_by_key(defender.participant_id, key, fallback), fight_back


def hit_rolls_apply(service: CombatService, attacker: CombatParticipant, target: CombatParticipant) -> bool:
    """Rolls are off by config (e2e), without a skill service, and for phantoms (hallucinations keep their rules)."""
    if not get_config().game.combat_hit_rolls_enabled or service.skill_service is None:
        return False
    return CombatParticipantType.PHANTOM not in (attacker.participant_type, target.participant_type)


async def resolve_exchange(
    service: CombatService, attacker: CombatParticipant, defender: CombatParticipant
) -> HitOutcome:
    """Roll one swing. The defender only rolls when the attack roll succeeded."""
    skills = service.skill_service
    if skills is None:
        return HitOutcome.HIT  # no skill service, no rolls (hit_rolls_apply says the same)
    attack, firearm = await _attack_roll(skills, attacker)
    defense, fight_back = (None, False)
    if attack.is_success:
        defense, fight_back = await _defense_roll(skills, defender, firearm)
    outcome = resolve_opposed(attack, defense, fight_back)
    logger.debug(
        "Swing resolved",
        attacker=attacker.name,
        defender=defender.name,
        attack=attack.value,
        defense=defense.value if defense else None,
        fight_back=fight_back,
        outcome=outcome.value,
    )
    return outcome


_LINES: dict[HitOutcome, str] = {
    HitOutcome.MISS: "{attacker} attacks {defender} and misses.",
    HitOutcome.DODGED: "{defender} dodges {attacker}'s attack.",
    HitOutcome.FOUGHT_BACK: "{defender} fights back against {attacker}!",
}


async def _counter_damage(service: CombatService, defender: CombatParticipant, attacker: CombatParticipant) -> int:
    """A player strikes back at full weapon damage; an NPC's counter on a player is capped at 1 for now."""
    from server.services.combat_turn_participant_actions import resolve_player_attack_damage

    config = get_config()
    if defender.participant_type == CombatParticipantType.PLAYER:
        damage, _ = await resolve_player_attack_damage(service, defender, attacker, config)
        return damage
    damage = resolve_npc_attack_damage(
        defender.npc_base_stats, defender.npc_behavior_config, fallback=config.game.basic_unarmed_damage
    )
    return min(damage, 1) if attacker.participant_type == CombatParticipantType.PLAYER else damage


async def _announce(service: CombatService, combat: CombatInstance, outcome: HitOutcome, line: str) -> None:
    integration = service.get_npc_combat_integration_service()
    if integration is None:
        return
    event_type = "combat_miss" if outcome is HitOutcome.MISS else "combat_defended"
    _ = await integration.get_messaging_integration().broadcast_swing_result(
        event_type, str(combat.room_id), str(combat.combat_id), line
    )


async def resolve_stopped_swing(
    service: CombatService,
    combat: CombatInstance,
    attacker: CombatParticipant,
    defender: CombatParticipant,
    outcome: HitOutcome,
) -> CombatResult:
    """
    Carry out a swing that did not land: announce it, pay the defence threat, and deliver any counter-blow.

    The result describes the swing that was asked for (no damage, its target alive), even when the counter-blow
    ended the fight.
    """
    line = _LINES[outcome].format(attacker=attacker.name, defender=defender.name)
    await _announce(service, combat, outcome, line)
    combat_ended = False
    if (
        outcome is not HitOutcome.MISS
        and defender.participant_type == CombatParticipantType.PLAYER
        and attacker.participant_type == CombatParticipantType.NPC
    ):
        add_utility_threat(
            combat,
            attacker.participant_id,
            defender.participant_id,
            amount=get_config().game.aggro_defense_threat,
            npc_participant=attacker,
        )
    if outcome is HitOutcome.FOUGHT_BACK:
        damage = await _counter_damage(service, defender, attacker)
        died, mortally_wounded, early = await service.apply_damage_and_check_involuntary_flee(
            combat, defender, attacker, damage
        )
        counter = early or await service.finalize_attack_result(
            combat, defender, attacker, damage, died, mortally_wounded, attacker.participant_id
        )
        combat_ended = counter.combat_ended
    else:
        await service.handle_combat_completion(combat, combat_ended)
    return CombatResult(
        success=True, damage=0, target_died=False, combat_ended=combat_ended, message=line, combat_id=combat.combat_id
    )
