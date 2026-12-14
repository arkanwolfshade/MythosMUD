"""Unit tests for ``PlayerSnapshot``: the player record runtime code reads and mirrors changes onto (ADR-029 step 9e)."""

from __future__ import annotations

import json
import uuid
from typing import cast
from uuid import uuid4

import pytest

from server.models.game import PositionState
from server.models.player_snapshot import PlayerSnapshot

PID = str(uuid.uuid4())
USER = str(uuid.uuid4())


def test_the_snapshot_starts_with_the_column_defaults_and_is_not_an_orm_row() -> None:
    snap = PlayerSnapshot(player_id=PID, user_id=USER, name="Seeker")

    assert (snap.level, snap.experience_points, snap.is_admin, snap.profession_id, snap.inventory) == (1, 0, 0, 0, "[]")
    assert snap.current_room_id == "earth_arkhamcity_sanitarium_room_foyer_001" and not snap.is_deleted
    assert snap.get_stats()["current_dp"] == 20 and snap.get_equipped_items() == {}
    assert not hasattr(snap, "_sa_instance_state")  # nothing for a session to attach to


@pytest.mark.parametrize(
    ("stored", "current_dp"),
    [
        (json.dumps({"current_dp": 12, "position": "sitting"}), 12),  # legacy rows stored the JSON as text
        ({"current_dp": 5}, 5),  # no position: standing is added
        ("not json at all", 20),  # unreadable values give the default stats
        (json.dumps([1, 2, 3]), 20),
        (42, 20),
    ],
)
def test_stored_stats_of_any_shape_read_as_a_stats_dict(stored: object, current_dp: int) -> None:
    snap = PlayerSnapshot(player_id=PID, user_id=USER, name="Seeker", stats=cast(dict[str, object], stored))

    stats = snap.get_stats()

    assert stats["current_dp"] == current_dp
    assert "position" in stats


def test_snapshot_get_stats() -> None:
    """Test PlayerSnapshot.get_stats() returns stats dictionary."""
    player_id = str(uuid4())
    user_id = str(uuid4())
    player = PlayerSnapshot(
        player_id=player_id,
        user_id=user_id,
        name="TestPlayer",
        stats={"strength": 60, "dexterity": 55},
    )

    stats = player.get_stats()

    # get_stats() automatically adds "position": "standing" if not present
    assert stats["strength"] == 60
    assert stats["dexterity"] == 55
    assert "position" in stats


def test_snapshot_get_stats_default() -> None:
    """Test PlayerSnapshot.get_stats() returns default stats if not set."""
    player_id = str(uuid4())
    user_id = str(uuid4())
    player = PlayerSnapshot(player_id=player_id, user_id=user_id, name="TestPlayer")

    stats = player.get_stats()

    # Should return default stats structure
    assert isinstance(stats, dict)
    assert "strength" in stats or stats == {}


def test_snapshot_default_stats_have_no_lucidity() -> None:
    """Lucidity lives in player_lucidity (ADR-029 step 3a): a new player's stats never carry a copy."""
    player = PlayerSnapshot(player_id=str(uuid4()), user_id=str(uuid4()), name="TestPlayer")

    assert "lucidity" not in player.get_stats()


def test_snapshot_set_stats() -> None:
    """Test PlayerSnapshot.set_stats() updates stats dictionary."""
    player_id = str(uuid4())
    user_id = str(uuid4())
    player = PlayerSnapshot(player_id=player_id, user_id=user_id, name="TestPlayer")

    new_stats: dict[str, object] = {"strength": 70, "constitution": 65}
    player.set_stats(new_stats)

    stats = player.get_stats()
    # get_stats() automatically adds "position": "standing" if not present
    assert stats["strength"] == 70
    assert stats["constitution"] == 65
    assert "position" in stats


def test_snapshot_get_inventory() -> None:
    """Test PlayerSnapshot.get_inventory() parses JSON inventory."""
    player_id = str(uuid4())
    user_id = str(uuid4())
    player = PlayerSnapshot(
        player_id=player_id,
        user_id=user_id,
        name="TestPlayer",
        inventory='[{"id": "item1", "name": "Sword"}]',
    )

    inventory = player.get_inventory()

    assert inventory == [{"id": "item1", "name": "Sword"}]


def test_snapshot_get_inventory_empty() -> None:
    """Test PlayerSnapshot.get_inventory() handles empty inventory."""
    player_id = str(uuid4())
    user_id = str(uuid4())
    player = PlayerSnapshot(
        player_id=player_id,
        user_id=user_id,
        name="TestPlayer",
        inventory="[]",
    )

    inventory = player.get_inventory()

    assert inventory == []


def test_snapshot_set_inventory() -> None:
    """Test PlayerSnapshot.set_inventory() serializes to JSON."""
    player_id = str(uuid4())
    user_id = str(uuid4())
    player = PlayerSnapshot(player_id=player_id, user_id=user_id, name="TestPlayer")

    new_inventory = [{"id": "item2", "name": "Shield"}]
    player.set_inventory(new_inventory)

    assert player.get_inventory() == new_inventory


def test_snapshot_set_inventory_serializes_uuid_values() -> None:
    """UUID fields in inventory entries should serialize to strings."""
    player_id = str(uuid4())
    user_id = str(uuid4())
    player = PlayerSnapshot(player_id=player_id, user_id=user_id, name="TestPlayer")

    instance_id = uuid4()
    new_inventory: list[dict[str, object]] = [{"item_instance_id": instance_id, "name": "Relic"}]

    player.set_inventory(new_inventory)

    inventory = player.get_inventory()
    assert inventory[0]["item_instance_id"] == str(instance_id)


def test_snapshot_get_equipped_items() -> None:
    """Test PlayerSnapshot.get_equipped_items() returns equipped items from _equipped_items attribute."""
    player_id = str(uuid4())
    user_id = str(uuid4())
    player = PlayerSnapshot(player_id=player_id, user_id=user_id, name="TestPlayer")

    # Set equipped items using the method
    player.set_equipped_items({"weapon": {"item_id": "sword"}, "armor": {"item_id": "leather"}})

    equipped = player.get_equipped_items()

    assert equipped == {"weapon": {"item_id": "sword"}, "armor": {"item_id": "leather"}}


def test_snapshot_get_equipped_items_empty() -> None:
    """Test PlayerSnapshot.get_equipped_items() returns empty dict if no equipped items."""
    player_id = str(uuid4())
    user_id = str(uuid4())
    player = PlayerSnapshot(
        player_id=player_id,
        user_id=user_id,
        name="TestPlayer",
        stats={},
    )

    equipped = player.get_equipped_items()

    assert equipped == {}


def test_snapshot_set_equipped_items() -> None:
    """Test PlayerSnapshot.set_equipped_items() updates equipped items in stats."""
    player_id = str(uuid4())
    user_id = str(uuid4())
    player = PlayerSnapshot(player_id=player_id, user_id=user_id, name="TestPlayer")

    new_equipped = {"weapon": {"item_id": "axe"}, "shield": {"item_id": "round"}}
    player.set_equipped_items(new_equipped)

    assert player.get_equipped_items() == new_equipped


def test_snapshot_is_alive() -> None:
    """Test PlayerSnapshot.is_alive() returns True when current_dp > 0."""
    player_id = str(uuid4())
    user_id = str(uuid4())
    player = PlayerSnapshot(
        player_id=player_id,
        user_id=user_id,
        name="TestPlayer",
        stats={"current_dp": 10},
    )

    assert player.is_alive() is True


def test_snapshot_is_alive_false() -> None:
    """Test PlayerSnapshot.is_alive() returns False when current_dp <= 0."""
    player_id = str(uuid4())
    user_id = str(uuid4())
    player = PlayerSnapshot(
        player_id=player_id,
        user_id=user_id,
        name="TestPlayer",
        stats={"current_dp": 0},
    )

    assert player.is_alive() is False


def test_snapshot_is_mortally_wounded() -> None:
    """Test PlayerSnapshot.is_mortally_wounded() returns True when current_dp < 0."""
    player_id = str(uuid4())
    user_id = str(uuid4())
    player = PlayerSnapshot(
        player_id=player_id,
        user_id=user_id,
        name="TestPlayer",
        stats={"current_dp": -5},
    )

    assert player.is_mortally_wounded() is True


def test_snapshot_is_mortally_wounded_false() -> None:
    """Test PlayerSnapshot.is_mortally_wounded() returns False when current_dp >= 0."""
    player_id = str(uuid4())
    user_id = str(uuid4())
    player = PlayerSnapshot(
        player_id=player_id,
        user_id=user_id,
        name="TestPlayer",
        stats={"current_dp": 10},
    )

    assert player.is_mortally_wounded() is False


def test_snapshot_is_dead() -> None:
    """Test PlayerSnapshot.is_dead() returns True when current_dp <= -10."""
    player_id = str(uuid4())
    user_id = str(uuid4())
    player = PlayerSnapshot(
        player_id=player_id,
        user_id=user_id,
        name="TestPlayer",
        stats={"current_dp": -10},
    )

    assert player.is_dead() is True


def test_snapshot_is_dead_false() -> None:
    """Test PlayerSnapshot.is_dead() returns False when current_dp > -10."""
    player_id = str(uuid4())
    user_id = str(uuid4())
    player = PlayerSnapshot(
        player_id=player_id,
        user_id=user_id,
        name="TestPlayer",
        stats={"current_dp": -5},
    )

    assert player.is_dead() is False


def test_snapshot_is_mortally_wounded_uses_stats_int_coercion() -> None:
    """String DP values are coerced via _stats_int before mortally-wounded check."""
    player = PlayerSnapshot(
        player_id=str(uuid4()),
        user_id=str(uuid4()),
        name="TestPlayer",
        stats={"current_dp": "-5"},
    )
    assert player.is_mortally_wounded() is True
    assert player.is_dead() is False


def test_snapshot_is_dead_uses_stats_int_nan_default() -> None:
    """Non-finite DP values fall back to default 0 via _stats_int."""
    player = PlayerSnapshot(
        player_id=str(uuid4()),
        user_id=str(uuid4()),
        name="TestPlayer",
        stats={"current_dp": float("nan")},
    )
    assert player.is_mortally_wounded() is True
    assert player.is_dead() is False


def test_snapshot_get_health_state() -> None:
    """Test PlayerSnapshot.get_health_state() returns correct state."""
    player_id = str(uuid4())
    user_id = str(uuid4())

    # Alive
    player1 = PlayerSnapshot(
        player_id=player_id,
        user_id=user_id,
        name="TestPlayer1",
        stats={"current_dp": 10},
    )
    assert player1.get_health_state() == "alive"

    # Mortally wounded
    player2 = PlayerSnapshot(
        player_id=str(uuid4()),
        user_id=user_id,
        name="TestPlayer2",
        stats={"current_dp": -5},
    )
    assert player2.get_health_state() == "mortally_wounded"

    # Dead
    player3 = PlayerSnapshot(
        player_id=str(uuid4()),
        user_id=user_id,
        name="TestPlayer3",
        stats={"current_dp": -10},
    )
    assert player3.get_health_state() == "dead"


def test_snapshot_is_admin_user() -> None:
    """Test PlayerSnapshot.is_admin_user() returns True when is_admin > 0."""
    player_id = str(uuid4())
    user_id = str(uuid4())
    player = PlayerSnapshot(
        player_id=player_id,
        user_id=user_id,
        name="TestPlayer",
        is_admin=1,
    )

    assert player.is_admin_user() is True


def test_snapshot_is_admin_user_false() -> None:
    """Test PlayerSnapshot.is_admin_user() returns False when is_admin == 0."""
    player_id = str(uuid4())
    user_id = str(uuid4())
    player = PlayerSnapshot(
        player_id=player_id,
        user_id=user_id,
        name="TestPlayer",
        is_admin=0,
    )

    assert player.is_admin_user() is False


def test_snapshot_set_admin_status() -> None:
    """Test PlayerSnapshot.set_admin_status() updates is_admin."""
    player_id = str(uuid4())
    user_id = str(uuid4())
    player = PlayerSnapshot(
        player_id=player_id,
        user_id=user_id,
        name="TestPlayer",
        is_admin=0,
    )

    player.set_admin_status(True)

    assert player.is_admin == 1
    assert player.is_admin_user() is True


def test_snapshot_set_admin_status_false() -> None:
    """Test PlayerSnapshot.set_admin_status(False) sets is_admin to 0."""
    player_id = str(uuid4())
    user_id = str(uuid4())
    player = PlayerSnapshot(
        player_id=player_id,
        user_id=user_id,
        name="TestPlayer",
        is_admin=1,
    )

    player.set_admin_status(False)

    assert player.is_admin == 0
    assert player.is_admin_user() is False


def test_snapshot_get_health_percentage() -> None:
    """Test PlayerSnapshot.get_health_percentage() calculates percentage correctly."""
    player_id = str(uuid4())
    user_id = str(uuid4())
    player = PlayerSnapshot(
        player_id=player_id,
        user_id=user_id,
        name="TestPlayer",
        stats={"current_dp": 10, "max_dp": 20},
    )

    percentage = player.get_health_percentage()

    assert percentage == 50.0


def test_snapshot_get_health_percentage_full() -> None:
    """Test PlayerSnapshot.get_health_percentage() returns 100.0 when at full health."""
    player_id = str(uuid4())
    user_id = str(uuid4())
    player = PlayerSnapshot(
        player_id=player_id,
        user_id=user_id,
        name="TestPlayer",
        stats={"current_dp": 20, "max_dp": 20},
    )

    percentage = player.get_health_percentage()

    assert percentage == 100.0


def test_snapshot_get_combat_stats() -> None:
    """Test PlayerSnapshot.get_combat_stats() returns combat-relevant stats."""
    player = PlayerSnapshot(
        player_id=str(uuid4()),
        user_id=str(uuid4()),
        name="TestPlayer",
        stats={"current_dp": 75, "max_dp": 100, "dexterity": 12},
    )
    combat_stats = player.get_combat_stats()
    assert combat_stats["current_dp"] == 75
    assert combat_stats["max_dp"] == 100
    assert combat_stats["dexterity"] == 12


def test_snapshot_get_combat_stats_defaults() -> None:
    """Test PlayerSnapshot.get_combat_stats() uses defaults when combat keys missing."""
    player = PlayerSnapshot(
        player_id=str(uuid4()),
        user_id=str(uuid4()),
        name="TestPlayer",
        stats={"strength": 50},
    )
    combat_stats = player.get_combat_stats()
    assert combat_stats["current_dp"] == 20
    assert combat_stats["max_dp"] == 20
    assert combat_stats["dexterity"] == 10


def test_snapshot_get_health_percentage_zero() -> None:
    """Test PlayerSnapshot.get_health_percentage() returns 0.0 when current_dp is 0."""
    player_id = str(uuid4())
    user_id = str(uuid4())
    player = PlayerSnapshot(
        player_id=player_id,
        user_id=user_id,
        name="TestPlayer",
        stats={"current_dp": 0, "max_dp": 20},
    )

    percentage = player.get_health_percentage()

    assert percentage == 0.0


def test_snapshot_apply_dp_decay_reduces_dp() -> None:
    """Test PlayerSnapshot.apply_dp_decay decreases DP and returns tuple."""
    player = PlayerSnapshot(
        player_id=str(uuid4()),
        user_id=str(uuid4()),
        name="TestPlayer",
        stats={"current_dp": 50, "max_dp": 100},
    )
    old_dp, new_dp, posture_changed = player.apply_dp_decay(amount=1)
    assert old_dp == 50
    assert new_dp == 49
    assert posture_changed is False
    assert player.get_stats()["current_dp"] == 49


def test_snapshot_apply_dp_decay_caps_at_negative_10() -> None:
    """Test PlayerSnapshot.apply_dp_decay caps DP at -10."""
    player = PlayerSnapshot(
        player_id=str(uuid4()),
        user_id=str(uuid4()),
        name="TestPlayer",
        stats={"current_dp": -10, "max_dp": 100},
    )
    old_dp, new_dp, _posture_changed = player.apply_dp_decay(amount=5)
    assert old_dp == -10
    assert new_dp == -10
    assert player.get_stats()["current_dp"] == -10


def test_snapshot_apply_dp_decay_changes_posture_when_crossing_zero() -> None:
    """Test PlayerSnapshot.apply_dp_decay sets posture to LYING when crossing to 0 or below."""
    player = PlayerSnapshot(
        player_id=str(uuid4()),
        user_id=str(uuid4()),
        name="TestPlayer",
        stats={"current_dp": 1, "max_dp": 100, "position": "standing"},
    )
    old_dp, new_dp, posture_changed = player.apply_dp_decay(amount=1)
    assert old_dp == 1
    assert new_dp == 0
    assert posture_changed is True
    assert player.get_stats()["position"] == PositionState.LYING


def test_snapshot_restore_to_full_health() -> None:
    """Test PlayerSnapshot.restore_to_full_health restores DP and posture."""
    player = PlayerSnapshot(
        player_id=str(uuid4()),
        user_id=str(uuid4()),
        name="TestPlayer",
        stats={"current_dp": 10, "max_dp": 100, "position": "lying"},
    )
    old_dp = player.restore_to_full_health()
    assert old_dp == 10
    stats = player.get_stats()
    assert stats["current_dp"] == 100
    assert stats["position"] == PositionState.STANDING


def test_snapshot_apply_dp_change_updates_dp() -> None:
    """Test PlayerSnapshot.apply_dp_change updates DP and returns state changes."""
    player = PlayerSnapshot(
        player_id=str(uuid4()),
        user_id=str(uuid4()),
        name="TestPlayer",
        stats={"current_dp": 50, "max_dp": 100},
    )
    old_dp, became_mortally_wounded, became_dead = player.apply_dp_change(30)
    assert old_dp == 50
    assert became_mortally_wounded is False
    assert became_dead is False
    assert player.get_stats()["current_dp"] == 30


def test_snapshot_apply_dp_change_became_mortally_wounded() -> None:
    """Test PlayerSnapshot.apply_dp_change detects crossing to mortally wounded (0 >= DP > -10)."""
    player = PlayerSnapshot(
        player_id=str(uuid4()),
        user_id=str(uuid4()),
        name="TestPlayer",
        stats={"current_dp": 50, "max_dp": 100, "position": "standing"},
    )
    old_dp, became_mortally_wounded, became_dead = player.apply_dp_change(0)
    assert old_dp == 50
    assert became_mortally_wounded is True
    assert became_dead is False
    assert player.get_stats()["position"] == PositionState.LYING


def test_snapshot_apply_dp_change_became_dead() -> None:
    """Test PlayerSnapshot.apply_dp_change detects crossing to dead (DP <= -10)."""
    player = PlayerSnapshot(
        player_id=str(uuid4()),
        user_id=str(uuid4()),
        name="TestPlayer",
        stats={"current_dp": 5, "max_dp": 100, "position": "standing"},
    )
    old_dp, became_mortally_wounded, became_dead = player.apply_dp_change(-10)
    assert old_dp == 5
    assert became_mortally_wounded is False
    assert became_dead is True
    assert player.get_stats()["position"] == PositionState.LYING
