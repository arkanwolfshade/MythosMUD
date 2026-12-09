"""
Unit tests for inventory command persistence helper functions.

Tests the persistence helper functions in inventory_commands.py.
"""

from unittest.mock import MagicMock

import pytest

from server.commands.inventory_command_helpers import clone_inventory
from server.models.player_snapshot import PlayerSnapshot

# pylint: disable=redefined-outer-name  # Reason: Test file - pytest fixture parameter names must match fixture names, causing intentional redefinitions
# pylint: disable=protected-access  # Reason: Test file - accessing protected members is standard practice for unit testing


@pytest.fixture
def mock_player():
    """Create a mock player."""
    player = MagicMock(spec=PlayerSnapshot)
    player.name = "TestPlayer"
    player.get_inventory = MagicMock(return_value=[{"item_name": "sword"}])
    return player


@pytest.fixture
def mock_persistence():
    """Create a mock persistence layer."""
    persistence = MagicMock()
    persistence.save_player = MagicMock()
    return persistence


def test_clone_inventory(mock_player):
    """Test _clone_inventory() clones player inventory."""
    result = clone_inventory(mock_player)
    assert result == [{"item_name": "sword"}]
    # Verify it's a deep copy (modifying result shouldn't affect original)
    result.append({"item_name": "shield"})
    assert len(mock_player.get_inventory()) == 1
