"""The plain ``PlayerSnapshot`` answers exactly as the ORM ``Player`` does (ADR-029 step 9e).

Both call the same state functions, so these tests feed the two the same stored values and compare every accessor, then
check that each satisfies ``PlayerData``, the type runtime code is annotated with.
"""

from __future__ import annotations

import copy
import json
import uuid
from typing import cast

import pytest
from sqlalchemy.orm.attributes import set_committed_value

from server.models.player import Player, PlayerInventory
from server.models.player_data import PLAYER_TYPES, PlayerData
from server.models.player_snapshot import PlayerSnapshot

PID = str(uuid.uuid4())
USER = str(uuid.uuid4())
HAT = {"head": {"item_id": "hat", "item_name": "Hat", "slot_type": "head", "quantity": 1}}
SLING = [{"item_id": "sling", "item_name": "Sling", "slot_type": "backpack", "quantity": 1}]


def _pair(
    *, stats: object = None, inventory: object = "[]", equipped_json: str | None = None
) -> tuple[Player, PlayerSnapshot]:
    """The ORM Player and the snapshot for the same stored values (stats may be any stored shape)."""
    orm = Player(player_id=PID, user_id=USER, name="Seeker", inventory=inventory)
    # A database load sets these without the coercion an assignment does, so odd stored shapes are possible.
    set_committed_value(orm, "stats", stats)
    set_committed_value(orm, "inventory", inventory)
    if equipped_json is not None:
        orm.inventory_record = PlayerInventory(player_id=PID, inventory_json="[]", equipped_json=equipped_json)
    # Stored values can be any shape (a dict, JSON text, garbage); the snapshot gets its own copy of a dict.
    snap = PlayerSnapshot(
        player_id=PID,
        user_id=USER,
        name="Seeker",
        inventory=cast(str, inventory),
        stats=cast(dict[str, object], copy.deepcopy(stats)),
        equipped_json=equipped_json,
    )
    return orm, snap


def _health(player: PlayerData) -> dict[str, object]:
    return {
        "stats": player.get_stats(),
        "alive": player.is_alive(),
        "mortal": player.is_mortally_wounded(),
        "dead": player.is_dead(),
        "state": player.get_health_state(),
        "combat": player.get_combat_stats(),
        "percent": player.get_health_percentage(),
    }


STATS_SCENARIOS: list[object] = [
    {"current_dp": 20, "max_dp": 20, "position": "standing", "constitution": 60, "size": 40, "dexterity": 33},
    {"current_dp": 5},  # no position: standing is added
    {"current_dp": 0, "max_dp": 20, "position": "lying"},
    {"current_dp": -9, "position": "lying"},
    {"current_dp": -10, "position": "lying"},
    {"current_dp": "7", "max_dp": 0, "position": "standing"},  # text DP, and a zero max that must not divide
    json.dumps({"current_dp": 12, "position": "sitting"}),  # legacy rows stored the JSON as text
    "not json at all",
    json.dumps([1, 2, 3]),
    42,
    {},
]


@pytest.mark.parametrize("stats", STATS_SCENARIOS, ids=[repr(s)[:40] for s in STATS_SCENARIOS])
def test_every_health_accessor_answers_as_the_orm_player_does(stats: object) -> None:
    orm, snap = _pair(stats=stats)

    assert _health(snap) == _health(orm)


@pytest.mark.parametrize(
    "stored",
    [json.dumps(SLING), SLING, "[]", None, "{not json", 7, json.dumps({"not": "a list"})],
    ids=["json", "list", "empty", "none", "garbage", "int", "object"],
)
def test_the_carried_stacks_read_as_the_orm_player_reads_them(stored: object) -> None:
    orm, snap = _pair(inventory=stored)

    assert snap.get_inventory() == orm.get_inventory()


def test_setting_the_carried_stacks_stores_the_same_text_and_handles_uuids() -> None:
    instance_id = uuid.uuid4()
    stacks = [{"item_id": "sling", "item_instance_id": instance_id, "quantity": 1}]
    orm, snap = _pair()

    orm.set_inventory(stacks)
    snap.set_inventory(stacks)

    assert snap.inventory == orm.inventory
    assert snap.get_inventory() == orm.get_inventory() == [{**stacks[0], "item_instance_id": str(instance_id)}]


@pytest.mark.parametrize(
    "equipped_json", [json.dumps(HAT), "{broken", json.dumps([1]), None], ids=["ok", "broken", "list", "none"]
)
def test_the_equipped_items_read_from_the_stored_json_as_the_orm_player_reads_them(equipped_json: str | None) -> None:
    orm, snap = _pair(equipped_json=equipped_json)

    assert snap.get_equipped_items() == orm.get_equipped_items()


def test_equipped_items_that_were_set_win_over_the_stored_json() -> None:
    orm, snap = _pair(equipped_json=json.dumps(HAT))
    chosen = {"hands": {"item_id": "club", "item_name": "Club", "slot_type": "hands", "quantity": 1}}

    orm.set_equipped_items(chosen)
    snap.set_equipped_items(chosen)

    assert snap.get_equipped_items() == orm.get_equipped_items() == chosen


@pytest.mark.parametrize("operation", ["decay", "restore", "set_to_dead", "set_to_mortal", "stat_changes"])
def test_the_mirroring_mutators_change_a_copy_as_they_change_the_orm_player(operation: str) -> None:
    orm, snap = _pair(stats={"current_dp": -3, "max_dp": 20, "position": "lying"})

    def run(player: PlayerData) -> object:
        if operation == "decay":
            return player.apply_dp_decay(2)
        if operation == "restore":
            return player.restore_to_full_health()
        if operation == "set_to_dead":
            return player.apply_dp_change(-12)
        if operation == "set_to_mortal":
            return player.apply_dp_change(-1)
        player.apply_stat_changes({"corruption": 4, "current_dp": 9})
        return None

    assert run(snap) == run(orm)
    assert snap.get_stats() == orm.get_stats()


def test_the_admin_flag_is_set_and_read_as_on_the_orm_player() -> None:
    orm, snap = _pair()

    for player in (orm, snap):
        assert not player.is_admin_user()
        player.set_admin_status(True)
        assert player.is_admin_user() and player.is_admin == 1
        player.set_admin_status(False)
        assert not player.is_admin_user() and player.is_admin == 0


def test_the_snapshot_defaults_match_a_new_orm_player_and_it_is_not_an_orm_row() -> None:
    snap = PlayerSnapshot(player_id=PID, user_id=USER, name="Seeker")

    assert (snap.level, snap.experience_points, snap.is_admin, snap.profession_id, snap.inventory) == (1, 0, 0, 0, "[]")
    assert snap.current_room_id == "earth_arkhamcity_sanitarium_room_foyer_001" and not snap.is_deleted
    assert not hasattr(snap, "_sa_instance_state")  # nothing for a session to attach to


def _name_of(player: PlayerData) -> str:
    return player.name


def test_the_orm_player_and_the_snapshot_both_satisfy_player_data() -> None:
    """The type check on these calls is the test: runtime code annotated ``PlayerData`` accepts either."""
    orm, snap = _pair()

    assert _name_of(orm) == _name_of(snap) == "Seeker"


def test_player_types_recognises_both_kinds_of_player_and_nothing_else() -> None:
    """``isinstance`` checks on a player accept an ORM row or a snapshot, and reject other objects."""
    orm, snap = _pair()

    assert isinstance(orm, PLAYER_TYPES) and isinstance(snap, PLAYER_TYPES)
    assert not isinstance(object(), PLAYER_TYPES) and not isinstance({"name": "Seeker"}, PLAYER_TYPES)
