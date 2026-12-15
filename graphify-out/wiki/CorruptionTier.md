# CorruptionTier

> 72 nodes

## Key Concepts

- **CorruptionTier** (48 connections) — `server/models/corruption.py`
- **corruption.py** (31 connections) — `server/models/corruption.py`
- **test_corruption_reactions.py** (23 connections) — `server/tests/unit/npc/test_corruption_reactions.py`
- **compute_tier()** (21 connections) — `server/models/corruption.py`
- **format_occupant_display_name()** (20 connections) — `server/realtime/occupant_display.py`
- **occupant_display.py** (16 connections) — `server/realtime/occupant_display.py`
- **test_occupant_display.py** (16 connections) — `server/tests/unit/realtime/test_occupant_display.py`
- **corruption_tier_cache.py** (14 connections) — `server/services/corruption_tier_cache.py`
- **build_corruption_aware_greeting()** (13 connections) — `server/npc/corruption_reactions.py`
- **corruption_reactions.py** (13 connections) — `server/npc/corruption_reactions.py`
- **corruption_hostility_scale()** (9 connections) — `server/npc/corruption_reactions.py`
- **_reset_cache()** (9 connections) — `server/tests/unit/npc/test_corruption_reactions.py`
- **_reset_cache()** (9 connections) — `server/tests/unit/realtime/test_occupant_display.py`
- **_pick_greeting()** (7 connections) — `server/npc/corruption_reactions.py`
- **_no_grace_patches()** (7 connections) — `server/tests/unit/realtime/test_occupant_display.py`
- **test_corruption.py** (7 connections) — `server/tests/unit/models/test_corruption.py`
- **_apply_grace_badges()** (6 connections) — `server/realtime/occupant_display.py`
- **test_compute_tier_boundaries()** (6 connections) — `server/tests/unit/models/test_corruption.py`
- **test_an_authored_greeting_stays_speech_and_a_default_gesture_is_a_room_emote()** (6 connections) — `server/tests/unit/npc/test_corruption_reactions.py`
- **test_format_occupant_display_name_no_badge_when_touched()** (6 connections) — `server/tests/unit/realtime/test_occupant_display.py`
- **test_a_marked_players_greeting_never_reaches_the_room()** (5 connections) — `server/tests/unit/npc/test_corruption_reactions.py`
- **test_build_corruption_aware_greeting_fires_on_entry_to_the_npcs_room()** (5 connections) — `server/tests/unit/npc/test_corruption_reactions.py`
- **test_pick_greeting_uses_normal_greeting_for_touched_player()** (5 connections) — `server/tests/unit/npc/test_corruption_reactions.py`
- **test_format_occupant_display_name_badge_defiled()** (5 connections) — `server/tests/unit/realtime/test_occupant_display.py`
- **test_format_occupant_display_name_badge_from_marked()** (5 connections) — `server/tests/unit/realtime/test_occupant_display.py`
- *... and 47 more nodes in this community*

## Relationships

- [test_player_presence_tracker.py](test_player_presence_tracker.py.md) (9 shared connections)
- [CorruptionService](CorruptionService.md) (9 shared connections)
- [NPCEventReaction](NPCEventReaction.md) (9 shared connections)
- [server/models/__init__.py](server-models-__init__.py.md) (8 shared connections)
- [test_passive_corruption_flux_service.py](test_passive_corruption_flux_service.py.md) (6 shared connections)
- [look_helpers.py](look_helpers.py.md) (5 shared connections)
- [player_service.py](player_service.py.md) (4 shared connections)
- [PassiveCorruptionFluxService](PassiveCorruptionFluxService.md) (4 shared connections)
- [test_look_player.py](test_look_player.py.md) (3 shared connections)
- [test_spell_effects.py](test_spell_effects.py.md) (3 shared connections)
- [test_first_exposure.py](test_first_exposure.py.md) (3 shared connections)
- [test_scripted_actions.py](test_scripted_actions.py.md) (3 shared connections)

## Source Files

- `server/models/corruption.py`
- `server/npc/corruption_reactions.py`
- `server/realtime/occupant_display.py`
- `server/services/corruption_tier_cache.py`
- `server/tests/unit/models/test_corruption.py`
- `server/tests/unit/npc/test_corruption_reactions.py`
- `server/tests/unit/realtime/test_occupant_display.py`

## Audit Trail

- EXTRACTED: 222 (87%)
- INFERRED: 33 (13%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*