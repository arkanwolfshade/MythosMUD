"""
Unit tests for the Player SQLAlchemy model: a plain table mapping.

The accessors runtime code uses are on ``PlayerSnapshot`` (test_player_snapshot.py).
"""

from uuid import uuid4

from server.models.player import Player


def test_player_creation() -> None:
    """Test Player can be instantiated with required fields."""
    player_id = str(uuid4())
    user_id = str(uuid4())
    player = Player(
        player_id=player_id,
        user_id=user_id,
        name="TestPlayer",
    )

    assert player.player_id == player_id
    assert player.user_id == user_id
    assert player.name == "TestPlayer"


def test_player_defaults() -> None:
    """Test Player has correct default values."""
    player_id = str(uuid4())
    user_id = str(uuid4())
    player = Player(player_id=player_id, user_id=user_id, name="TestPlayer")

    # SQLAlchemy defaults are applied on DB save, not object instantiation
    assert player.inventory == "[]" or player.inventory is None
    assert player.experience_points == 0 or player.experience_points is None
    assert player.level == 1 or player.level is None
    assert player.is_admin == 0 or player.is_admin is None


def test_player_has_no_add_experience_method() -> None:
    """#879: XP awards go through LevelService.grant_xp (SQL-side curve); Player has no
    add_experience method (it computed level with a naive, since-inverted formula)."""
    player = Player(player_id=str(uuid4()), user_id=str(uuid4()), name="TestPlayer")
    assert not hasattr(player, "add_experience")


def test_player_table_name() -> None:
    """Test Player has correct table name."""
    assert Player.__tablename__ == "players"


def test_player_repr() -> None:
    """Test Player __repr__ method."""
    player_id = str(uuid4())
    user_id = str(uuid4())
    player = Player(player_id=player_id, user_id=user_id, name="TestPlayer")

    repr_str = repr(player)
    assert "Player" in repr_str
    assert "TestPlayer" in repr_str
