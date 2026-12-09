"""Unit tests for server.commands.inventory_get_command internal paths."""

from __future__ import annotations

import uuid
from typing import cast
from unittest.mock import AsyncMock, MagicMock, patch

import pytest

from server.commands.inventory_get_command import (
    GetCommandRuntime,
    GetItemSpec,
    _container_transfer_messages,
    _get_from_container_path,
    _get_transfer_out_of_container,
    _handle_get_from_room,
    handle_get_command,
)
from server.models.player_snapshot import PlayerSnapshot

from .inventory_commands_test_support import PickupTestWiring, command_result_text


def test_container_transfer_messages() -> None:
    texts = _container_transfer_messages("Alice", "chest", 2, "coin")
    assert "chest" in texts["result"]
    assert "Alice" in texts["room_message"]


@pytest.mark.asyncio
async def test_get_transfer_out_of_container_error() -> None:
    player = MagicMock(spec=PlayerSnapshot)
    player.name = "P"
    with patch(
        "server.commands.inventory_get_command.transfer_item_from_container",
        new_callable=AsyncMock,
        return_value={"error": "nope"},
    ):
        result = await _get_transfer_out_of_container(MagicMock(), MagicMock(), player, uuid.uuid4(), {}, 1, "bag")
    assert result == {"result": "nope"}


@pytest.mark.asyncio
async def test_get_transfer_out_of_container_success() -> None:
    player = MagicMock(spec=PlayerSnapshot)
    player.name = "P"
    player.player_id = uuid.uuid4()
    with patch(
        "server.commands.inventory_get_command.transfer_item_from_container",
        new_callable=AsyncMock,
        return_value={"success": True, "transfer_quantity": 1, "item_display_name": "coin"},
    ):
        result = await _get_transfer_out_of_container(MagicMock(), MagicMock(), player, uuid.uuid4(), {}, 1, "bag")
    assert "You get" in str(result["result"])
    assert result["game_log_channel"] == "game-log"


@pytest.mark.asyncio
async def test_get_transfer_out_of_container_not_success() -> None:
    player = MagicMock(spec=PlayerSnapshot)
    with patch(
        "server.commands.inventory_get_command.transfer_item_from_container",
        new_callable=AsyncMock,
        return_value={"success": False},
    ):
        result = await _get_transfer_out_of_container(MagicMock(), MagicMock(), player, uuid.uuid4(), {}, 1, "bag")
    assert "Failed to transfer" in str(result["result"])


@pytest.mark.asyncio
async def test_handle_get_from_room_index_error() -> None:
    player = MagicMock(spec=PlayerSnapshot)
    player.player_id = uuid.uuid4()
    player.name = "P"
    rm = MagicMock()
    rm.list_room_drops.return_value = []
    with patch(
        "server.commands.inventory_get_command.resolve_pickup_item_index",
        return_value=(None, None, {"result": "bad index"}),
    ):
        result = await _handle_get_from_room(MagicMock(), MagicMock(), player, "room_1", "coin", None, rm)
    assert result == {"result": "bad index"}


@pytest.mark.asyncio
async def test_handle_get_from_room_unresolved_index() -> None:
    player = MagicMock(spec=PlayerSnapshot)
    player.player_id = uuid.uuid4()
    player.name = "P"
    with patch(
        "server.commands.inventory_get_command.resolve_pickup_item_index",
        return_value=(None, None, None),
    ):
        result = await _handle_get_from_room(MagicMock(), MagicMock(), player, "room_1", "coin", None, MagicMock())
    assert "Could not resolve" in str(result["result"])


@pytest.mark.asyncio
async def test_handle_get_from_room_invalid_quantity() -> None:
    player = MagicMock(spec=PlayerSnapshot)
    player.player_id = uuid.uuid4()
    player.name = "P"
    rm = MagicMock()
    rm.list_room_drops.return_value = [{"quantity": 1}]
    with patch(
        "server.commands.inventory_get_command.resolve_pickup_item_index",
        return_value=(0, None, None),
    ):
        result = await _handle_get_from_room(MagicMock(), MagicMock(), player, "room_1", "coin", 0, rm)
    assert "positive" in str(result["result"]).lower()


@pytest.mark.asyncio
async def test_get_from_container_path_missing_container() -> None:
    player = MagicMock(spec=PlayerSnapshot)
    player.current_room_id = "room_1"
    player.name = "P"
    rt = GetCommandRuntime(MagicMock(), MagicMock(), MagicMock(), MagicMock(), MagicMock())
    spec = GetItemSpec(player=player, item_name="coin", container_name="chest", quantity=1)
    with (
        patch("server.commands.inventory_get_command.find_container_in_room", return_value=(None, None)),
        patch(
            "server.commands.inventory_get_command.find_wearable_container",
            new_callable=AsyncMock,
            return_value=(None, None),
        ),
    ):
        result = await _get_from_container_path(rt, spec)
    assert "don't see" in str(result["result"]).lower()


@pytest.mark.asyncio
async def test_get_from_container_path_item_not_in_container() -> None:
    player = MagicMock(spec=PlayerSnapshot)
    player.current_room_id = "room_1"
    player.name = "P"
    rt = GetCommandRuntime(MagicMock(), MagicMock(), MagicMock(), MagicMock(), MagicMock())
    spec = GetItemSpec(player=player, item_name="coin", container_name="chest", quantity=1)
    container_id = uuid.uuid4()
    with (
        patch(
            "server.commands.inventory_get_command.find_container_in_room",
            return_value=({"id": str(container_id)}, container_id),
        ),
        patch(
            "server.commands.inventory_get_command.parse_container_items",
            return_value=([{"item_name": "other"}], container_id),
        ),
        patch(
            "server.commands.inventory_get_command.find_item_in_container",
            return_value=(None, None),
        ),
    ):
        result = await _get_from_container_path(rt, spec)
    assert "don't see 'coin'" in str(result["result"])


@pytest.mark.asyncio
async def test_handle_get_command_player_not_found() -> None:
    with patch(
        "server.commands.inventory_get_command.resolve_state_and_player",
        new_callable=AsyncMock,
        return_value=(None, None, None, {"result": "missing"}),
    ):
        result = await handle_get_command({}, {"name": "X"}, MagicMock(), None, "X")
    assert result == {"result": "missing"}


@pytest.mark.asyncio
async def test_handle_get_command_uses_pickup_wiring() -> None:
    w = PickupTestWiring()
    stack = {"item_name": "coin", "quantity": 3}
    w.set_floor_stack(stack)
    with patch(
        "server.commands.inventory_get_command.validate_get_command_inputs",
        new_callable=AsyncMock,
        return_value=("coin", "room", None, MagicMock(), w.room_manager),
    ):
        with patch(
            "server.commands.inventory_get_command.complete_pickup_after_floor_extract",
            new_callable=AsyncMock,
            return_value={"result": "picked"},
        ):
            with patch(
                "server.commands.inventory_get_command.resolve_pickup_item_index",
                return_value=(0, None, None),
            ):
                result = await handle_get_command(
                    {"item": "coin", "container": "room"},
                    {"name": "TestPlayer"},
                    w.request,
                    None,
                    "TestPlayer",
                )
    assert command_result_text(result) == "picked"


@pytest.mark.asyncio
async def test_handle_get_command_passes_persistence_to_validation() -> None:
    """#711: the container service is resolved from persistence, not a phantom app.state entry.

    validate_get_command_inputs needs persistence to build/reuse the shared ContainerService, so
    guard the wiring -- passing `request` here instead silently reintroduces
    "Container service is unavailable." for every `get <item> from <container>`.
    """
    w = PickupTestWiring()
    w.set_floor_stack({"item_name": "coin", "quantity": 1})
    with (
        patch(
            "server.commands.inventory_get_command.validate_get_command_inputs",
            new_callable=AsyncMock,
            return_value=("coin", "room", None, MagicMock(), w.room_manager),
        ) as mock_validate,
        patch(
            "server.commands.inventory_get_command.complete_pickup_after_floor_extract",
            new_callable=AsyncMock,
            return_value={"result": "picked"},
        ),
        patch("server.commands.inventory_get_command.resolve_pickup_item_index", return_value=(0, None, None)),
    ):
        _ = await handle_get_command(
            {"item": "coin", "container": "room"},
            {"name": "TestPlayer"},
            w.request,
            None,
            "TestPlayer",
        )

    command_data, connection_manager, persistence = cast(tuple[object, object, object], mock_validate.call_args.args)
    assert command_data == {"item": "coin", "container": "room"}
    assert connection_manager is not None
    # Specifically the persistence layer, not the request -- both are truthy mocks, so identity
    # is the only assertion that actually catches the regression.
    assert persistence is w.persistence
    assert persistence is not w.request


def _chest_row(container_id: uuid.UUID, items: list[dict[str, object]]) -> dict[str, object]:
    """A room container as get_containers_by_room_id returns it: contents under items_json."""
    return {"container_id": str(container_id), "source_type": "environment", "items_json": items}


@pytest.mark.asyncio
async def test_get_from_container_path_reads_persistence_items_json() -> None:
    """`get sling from chest` finds items stored under items_json (they used to be invisible)."""
    player = MagicMock(spec=PlayerSnapshot)
    player.current_room_id = "room_1"
    player.name = "P"
    rt = GetCommandRuntime(MagicMock(), MagicMock(), MagicMock(), MagicMock(), MagicMock())
    spec = GetItemSpec(player=player, item_name="sling", container_name="chest", quantity=1)
    container_id = uuid.uuid4()
    sling: dict[str, object] = {"item_id": "pack_dark_ages.weapon.sling", "item_name": "Sling", "quantity": 1}
    transfer = AsyncMock(return_value={"result": "You get 1x Sling from chest."})
    with (
        patch(
            "server.commands.inventory_get_command.find_container_in_room",
            return_value=(_chest_row(container_id, [sling]), container_id),
        ),
        patch("server.commands.inventory_get_command._get_transfer_out_of_container", transfer),
    ):
        result = await _get_from_container_path(rt, spec)

    assert result == {"result": "You get 1x Sling from chest."}
    assert transfer.await_args is not None
    assert transfer.await_args.args[4] == sling


@pytest.mark.asyncio
async def test_get_from_empty_container_says_item_not_there() -> None:
    """An empty container is not "invalid container data": the item just is not in it."""
    player = MagicMock(spec=PlayerSnapshot)
    player.current_room_id = "room_1"
    player.name = "P"
    rt = GetCommandRuntime(MagicMock(), MagicMock(), MagicMock(), MagicMock(), MagicMock())
    spec = GetItemSpec(player=player, item_name="sling", container_name="chest", quantity=1)
    container_id = uuid.uuid4()
    with patch(
        "server.commands.inventory_get_command.find_container_in_room",
        return_value=(_chest_row(container_id, []), container_id),
    ):
        result = await _get_from_container_path(rt, spec)

    assert result == {"result": "You don't see 'sling' in chest."}
