# pyright: reportPrivateUsage=false
# Tests target flow helpers in communication_commands_flows (module-private by convention).
"""Unit tests for communication_commands_flows (bundles, message parsing, whisper IDs, room send)."""

from __future__ import annotations

import uuid
from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock

import pytest

from server.commands.communication_commands_flows import (
    _chat_send_with_room_bundle,
    _global_player_bundle,
    _message_from_command,
    _player_id_bundle,
    _room_player_bundle,
    _RoomChannelOutcomeConfig,
    _str_error_from_chat_result,
    _whisper_id_pair_or_error,
    flow_global_command,
    flow_local_command,
    flow_reply_command,
    flow_say_command,
    flow_system_command,
    flow_whisper_command,
)
from server.constants.message_category import MessageCategory
from server.services.user_manager import UserManager


def test_str_error_from_chat_result_string() -> None:
    assert _str_error_from_chat_result({"error": "boom"}) == "boom"


def test_str_error_from_chat_result_non_string_defaults() -> None:
    assert _str_error_from_chat_result({"error": 123}) == "Unknown error"
    assert _str_error_from_chat_result({}) == "Unknown error"


def test_message_from_command_missing_message() -> None:
    out = _message_from_command(
        {},
        "p",
        strip=True,
        usage="USAGE",
        empty_log="empty",
    )
    assert out == {"result": "USAGE", "category": MessageCategory.SYSTEM_ERROR}


def test_message_from_command_empty_after_strip() -> None:
    out = _message_from_command(
        {"message": "   "},
        "p",
        strip=True,
        usage="USAGE",
        empty_log="empty",
    )
    assert out == {"result": "USAGE", "category": MessageCategory.SYSTEM_ERROR}


def test_message_from_command_strip_true() -> None:
    out = _message_from_command(
        {"message": "  hi  "},
        "p",
        strip=True,
        usage="USAGE",
        empty_log="empty",
    )
    assert out == "hi"


def test_message_from_command_strip_false() -> None:
    out = _message_from_command(
        {"message": "  hi  "},
        "p",
        strip=False,
        usage="USAGE",
        empty_log="empty",
    )
    assert out == "  hi  "


def test_whisper_id_pair_self_whisper() -> None:
    pid = uuid.uuid4()
    a = SimpleNamespace(player_id=pid)
    b = SimpleNamespace(player_id=pid)
    out = _whisper_id_pair_or_error(a, b)
    assert out == {"result": "You cannot whisper to yourself"}


def test_whisper_id_pair_missing_id() -> None:
    a = SimpleNamespace()
    b = SimpleNamespace(player_id=uuid.uuid4())
    out = _whisper_id_pair_or_error(a, b)
    assert out == {"result": "Player ID not found.", "category": MessageCategory.SYSTEM_ERROR}


def test_whisper_id_pair_ok() -> None:
    sid = uuid.uuid4()
    tid = uuid.uuid4()
    a = SimpleNamespace(player_id=sid)
    b = SimpleNamespace(player_id=tid)
    pair = _whisper_id_pair_or_error(a, b)
    assert pair == (sid, tid)


@pytest.mark.asyncio
async def test_room_player_bundle_not_found() -> None:
    ps = MagicMock()
    ps.resolve_player_name = AsyncMock(return_value=None)
    assert await _room_player_bundle(ps, "ghost") == "Player not found."


@pytest.mark.asyncio
async def test_room_player_bundle_no_room() -> None:
    ps = MagicMock()
    po = MagicMock()
    po.current_room_id = None
    ps.resolve_player_name = AsyncMock(return_value=po)
    assert await _room_player_bundle(ps, "x") == "You are not in a room."


@pytest.mark.asyncio
async def test_room_player_bundle_no_primary_id() -> None:
    ps = MagicMock()
    po = SimpleNamespace(current_room_id="r1")
    ps.resolve_player_name = AsyncMock(return_value=po)
    assert await _room_player_bundle(ps, "x") == "Player ID not found."


@pytest.mark.asyncio
async def test_room_player_bundle_success() -> None:
    ps = MagicMock()
    pid = uuid.uuid4()
    po = SimpleNamespace(current_room_id="room_a", player_id=pid)
    ps.resolve_player_name = AsyncMock(return_value=po)
    bundle = await _room_player_bundle(ps, "x")
    assert isinstance(bundle, tuple)
    _o, rid, got_pid = bundle
    assert rid == "room_a"
    assert got_pid == pid


@pytest.mark.asyncio
async def test_global_player_bundle_level_too_low() -> None:
    ps = MagicMock()
    po = SimpleNamespace(level=0, player_id=uuid.uuid4())
    ps.resolve_player_name = AsyncMock(return_value=po)
    assert await _global_player_bundle(ps, "x") == "You must be at least level 1 to use global chat."


@pytest.mark.asyncio
async def test_global_player_bundle_non_int_level_coerced() -> None:
    ps = MagicMock()
    po = SimpleNamespace(level="bad", player_id=uuid.uuid4())
    ps.resolve_player_name = AsyncMock(return_value=po)
    out = await _global_player_bundle(ps, "x")
    assert out == "You must be at least level 1 to use global chat."


@pytest.mark.asyncio
async def test_global_player_bundle_success() -> None:
    ps = MagicMock()
    pid = uuid.uuid4()
    po = SimpleNamespace(level=5, player_id=pid)
    ps.resolve_player_name = AsyncMock(return_value=po)
    bundle = await _global_player_bundle(ps, "x")
    assert isinstance(bundle, tuple)
    _o, lvl, got = bundle
    assert lvl == 5
    assert got == pid


@pytest.mark.asyncio
async def test_player_id_bundle_success() -> None:
    ps = MagicMock()
    pid = uuid.uuid4()
    po = SimpleNamespace(player_id=pid)
    ps.resolve_player_name = AsyncMock(return_value=po)
    bundle = await _player_id_bundle(ps, "x")
    assert bundle == (po, pid)


@pytest.mark.asyncio
async def test_chat_send_with_room_bundle_success() -> None:
    ps = MagicMock()
    pid = uuid.uuid4()
    po = SimpleNamespace(current_room_id="r1", player_id=pid)
    ps.resolve_player_name = AsyncMock(return_value=po)
    cs = MagicMock()

    async def send(_c: object, _pid: object, m: str) -> object:
        assert m == "hello"
        return {"success": True}

    cfg = _RoomChannelOutcomeConfig(
        category=MessageCategory.CHAT_SAY,
        channel="say",
        success_fmt="OK: {0}",
        success_log="ok",
        fail_log="fail",
        err_label="ERR ",
    )
    out = await _chat_send_with_room_bundle(
        {"message": "x"},
        "alice",
        ps,
        cs,
        "hello",
        send,
        cfg,
    )
    assert out == {"result": "OK: hello", "category": MessageCategory.CHAT_SAY, "channel": "say"}


@pytest.mark.asyncio
async def test_chat_send_with_room_bundle_chat_failure() -> None:
    ps = MagicMock()
    po = SimpleNamespace(current_room_id="r1", player_id=uuid.uuid4())
    ps.resolve_player_name = AsyncMock(return_value=po)
    cs = MagicMock()

    async def send(_c: object, _pid: object, _m: str) -> object:
        return {"success": False, "error": "nope"}

    cfg = _RoomChannelOutcomeConfig(
        category=MessageCategory.CHAT_SAY,
        channel="say",
        success_fmt="OK: {0}",
        success_log="ok",
        fail_log="fail",
        err_label="ERR ",
    )
    out = await _chat_send_with_room_bundle(
        {},
        "alice",
        ps,
        cs,
        "hello",
        send,
        cfg,
    )
    assert out == {"result": "ERR nope"}


@pytest.mark.asyncio
async def test_chat_send_with_room_bundle_exception_returns_generic_message() -> None:
    """Unexpected exceptions must not leak str(e) to the client (PR #461)."""
    ps = MagicMock()
    po = SimpleNamespace(current_room_id="r1", player_id=uuid.uuid4())
    ps.resolve_player_name = AsyncMock(return_value=po)
    cs = MagicMock()

    async def send(_c: object, _pid: object, _m: str) -> object:
        raise RuntimeError("internal connection reset by peer")

    cfg = _RoomChannelOutcomeConfig(
        category=MessageCategory.CHAT_SAY,
        channel="say",
        success_fmt="OK: {0}",
        success_log="ok",
        fail_log="fail",
        err_label="ERR ",
    )
    out = await _chat_send_with_room_bundle(
        {"message": "x"},
        "alice",
        ps,
        cs,
        "hello",
        send,
        cfg,
    )
    assert out == {"result": "ERR Something went wrong. Please try again later."}
    assert "internal connection" not in out["result"]


@pytest.mark.asyncio
async def test_flow_say_command_success_broadcasts_room_message() -> None:
    """Flow-level test for say command success path."""
    pid = uuid.uuid4()
    player_obj = SimpleNamespace(current_room_id="room_a", player_id=pid)
    player_service = MagicMock()
    player_service.resolve_player_name = AsyncMock(return_value=player_obj)
    chat_service = MagicMock()
    send_say_message: AsyncMock = AsyncMock(return_value={"success": True, "message": {"id": "m1"}})
    chat_service.send_say_message = send_say_message

    container = SimpleNamespace(player_service=player_service, chat_service=chat_service, user_manager=None)
    request = SimpleNamespace(app=SimpleNamespace(state=SimpleNamespace(container=container)))

    out = await flow_say_command({"message": "hello room"}, request, "alice")

    assert out == {"result": "You say: hello room", "category": MessageCategory.CHAT_SAY, "channel": "say"}
    send_say_message.assert_awaited_once_with(pid, "hello room")


@pytest.mark.asyncio
async def test_flow_whisper_command_exception_returns_generic_message() -> None:
    """Flow-level test for whisper exception path: generic user-safe error."""
    sender_id = uuid.uuid4()
    target_id = uuid.uuid4()
    sender_obj = SimpleNamespace(player_id=sender_id)
    target_obj = SimpleNamespace(player_id=target_id)
    player_service = MagicMock()
    player_service.resolve_player_name = AsyncMock(side_effect=[sender_obj, target_obj])
    chat_service = MagicMock()
    chat_service.send_whisper_message = AsyncMock(side_effect=RuntimeError("socket reset by peer"))

    container = SimpleNamespace(player_service=player_service, chat_service=chat_service, user_manager=None)
    request = SimpleNamespace(app=SimpleNamespace(state=SimpleNamespace(container=container)))

    out = await flow_whisper_command({"target": "bob", "message": "psst"}, request, "alice")

    assert out == {
        "result": "Error sending whisper: Something went wrong. Please try again later.",
        "category": MessageCategory.SYSTEM_ERROR,
    }
    assert "socket reset" not in out["result"]


@pytest.mark.asyncio
async def test_flow_whisper_command_success_sends_private_message() -> None:
    """Flow-level test for whisper success path."""
    sender_id = uuid.uuid4()
    target_id = uuid.uuid4()
    sender_obj = SimpleNamespace(player_id=sender_id)
    target_obj = SimpleNamespace(player_id=target_id)
    player_service = MagicMock()
    player_service.resolve_player_name = AsyncMock(side_effect=[sender_obj, target_obj])
    chat_service = MagicMock()
    send_whisper_message: AsyncMock = AsyncMock(return_value={"success": True, "message": {"id": "wm1"}})
    chat_service.send_whisper_message = send_whisper_message

    container = SimpleNamespace(player_service=player_service, chat_service=chat_service, user_manager=None)
    request = SimpleNamespace(app=SimpleNamespace(state=SimpleNamespace(container=container)))

    out = await flow_whisper_command({"target": "bob", "message": "psst"}, request, "alice")

    assert out == {"result": "You whisper to bob: psst", "category": MessageCategory.CHAT_WHISPER, "channel": "whisper"}
    send_whisper_message.assert_awaited_once_with(sender_id, target_id, "psst")


@pytest.mark.asyncio
async def test_flow_reply_command_success_uses_container_services() -> None:
    """Reply flow resolves player/chat services from request container and sends whisper."""
    sender_id = uuid.uuid4()
    target_id = uuid.uuid4()
    sender_obj = SimpleNamespace(player_id=sender_id)
    target_obj = SimpleNamespace(player_id=target_id)

    player_service = MagicMock()
    player_service.resolve_player_name = AsyncMock(side_effect=[sender_obj, target_obj])
    chat_service = MagicMock()
    get_last_whisper_sender: MagicMock = MagicMock(return_value="bob")
    send_whisper_message: AsyncMock = AsyncMock(return_value={"success": True, "message": {"id": "m2"}})
    chat_service.get_last_whisper_sender = get_last_whisper_sender
    chat_service.send_whisper_message = send_whisper_message

    container = SimpleNamespace(player_service=player_service, chat_service=chat_service, user_manager=None)
    request = SimpleNamespace(app=SimpleNamespace(state=SimpleNamespace(container=container)))

    out = await flow_reply_command({"message": "back at you"}, request, "alice")

    assert out == {
        "result": "You whisper to bob: back at you",
        "category": MessageCategory.CHAT_WHISPER,
        "channel": "whisper",
    }
    get_last_whisper_sender.assert_called_once_with("alice")
    send_whisper_message.assert_awaited_once_with(sender_id, target_id, "back at you")


@pytest.mark.asyncio
async def test_flow_reply_command_no_last_sender_returns_user_message() -> None:
    """Reply flow returns user-safe guidance when no whisper sender is available."""
    sender_obj = SimpleNamespace(player_id=uuid.uuid4())
    player_service = MagicMock()
    player_service.resolve_player_name = AsyncMock(return_value=sender_obj)
    chat_service = MagicMock()
    chat_service.get_last_whisper_sender = MagicMock(return_value=None)

    container = SimpleNamespace(player_service=player_service, chat_service=chat_service, user_manager=None)
    request = SimpleNamespace(app=SimpleNamespace(state=SimpleNamespace(container=container)))

    out = await flow_reply_command({"message": "anyone there?"}, request, "alice")

    assert out == {"result": "No one has whispered to you recently."}


@pytest.mark.asyncio
async def test_flow_global_command_blocks_low_level_user() -> None:
    """Global flow enforces the level gate before sending chat."""
    player_obj = SimpleNamespace(level=0, player_id=uuid.uuid4())
    player_service = MagicMock()
    player_service.resolve_player_name = AsyncMock(return_value=player_obj)
    chat_service = MagicMock()
    send_global_message: AsyncMock = AsyncMock()
    chat_service.send_global_message = send_global_message

    container = SimpleNamespace(player_service=player_service, chat_service=chat_service, user_manager=None)
    request = SimpleNamespace(app=SimpleNamespace(state=SimpleNamespace(container=container)))

    out = await flow_global_command({"message": "forbidden global"}, request, "alice")

    assert out == {"result": "You must be at least level 1 to use global chat."}
    send_global_message.assert_not_awaited()


@pytest.mark.asyncio
async def test_flow_system_command_blocks_non_admin_user() -> None:
    """System flow enforces admin gate before system broadcast."""
    player_obj = SimpleNamespace(player_id=uuid.uuid4())
    player_service = MagicMock()
    player_service.resolve_player_name = AsyncMock(return_value=player_obj)
    chat_service = MagicMock()
    send_system_message: AsyncMock = AsyncMock()
    chat_service.send_system_message = send_system_message
    user_manager = MagicMock()
    user_manager.is_admin = AsyncMock(return_value=False)

    container = SimpleNamespace(player_service=player_service, chat_service=chat_service, user_manager=user_manager)
    request = SimpleNamespace(app=SimpleNamespace(state=SimpleNamespace(container=container)))

    out = await flow_system_command({"message": "forbidden system"}, request, "alice")

    assert out == {"result": "You must be an admin to send system messages.", "category": MessageCategory.SYSTEM_ERROR}
    send_system_message.assert_not_awaited()


def _container_request(player_obj: object, chat_service: object, user_manager: object | None = None) -> SimpleNamespace:
    player_service = MagicMock()
    player_service.resolve_player_name = AsyncMock(return_value=player_obj)
    container = SimpleNamespace(player_service=player_service, chat_service=chat_service, user_manager=user_manager)
    return SimpleNamespace(app=SimpleNamespace(state=SimpleNamespace(container=container)))


@pytest.mark.asyncio
async def test_flow_local_command_echo_is_tagged_chat_local() -> None:
    """The local echo carries category + channel so the client routes it to Chat without reading the text."""
    player_obj = SimpleNamespace(current_room_id="room_a", player_id=uuid.uuid4())
    chat_service = MagicMock()
    chat_service.send_local_message = AsyncMock(return_value={"success": True, "message": {"id": "m1"}})

    out = await flow_local_command({"message": "hi"}, _container_request(player_obj, chat_service), "alice")

    assert out == {"result": "You say locally: hi", "category": MessageCategory.CHAT_LOCAL, "channel": "local"}


@pytest.mark.asyncio
async def test_flow_global_command_echo_is_tagged_chat_global() -> None:
    player_obj = SimpleNamespace(level=3, player_id=uuid.uuid4())
    chat_service = MagicMock()
    chat_service.send_global_message = AsyncMock(return_value={"success": True, "message": {"id": "m1"}})

    out = await flow_global_command({"message": "hello world"}, _container_request(player_obj, chat_service), "alice")

    assert out == {
        "result": "You say (global): hello world",
        "category": MessageCategory.CHAT_GLOBAL,
        "channel": "global",
    }


@pytest.mark.asyncio
async def test_flow_system_command_echo_is_tagged_chat_admin() -> None:
    player_obj = SimpleNamespace(player_id=uuid.uuid4())
    chat_service = MagicMock()
    chat_service.send_system_message = AsyncMock(return_value={"success": True, "message": {"id": "m1"}})
    user_manager = MagicMock()
    user_manager.is_admin = AsyncMock(return_value=True)

    out = await flow_system_command(
        {"message": "maintenance"}, _container_request(player_obj, chat_service, user_manager), "alice"
    )

    assert out == {"result": "You system: maintenance", "category": MessageCategory.SYSTEM_INFO, "channel": "system"}


@pytest.mark.asyncio
async def test_flow_say_command_failure_is_not_tagged_as_chat() -> None:
    """A failed send is command output (an error line), not a chat line."""
    player_obj = SimpleNamespace(current_room_id="room_a", player_id=uuid.uuid4())
    chat_service = MagicMock()
    chat_service.send_say_message = AsyncMock(return_value={"success": False, "error": "muted"})

    out = await flow_say_command({"message": "hi"}, _container_request(player_obj, chat_service), "alice")

    assert out == {"result": "Error sending message: muted"}


@pytest.mark.asyncio
async def test_flow_system_command_denies_a_stranger_to_the_real_user_manager() -> None:
    """The real `UserManager.is_admin` is a coroutine function. Called without `await` it is truthy, which let everyone in."""
    player_obj = SimpleNamespace(player_id=uuid.uuid4())
    chat_service = MagicMock()
    send_system_message: AsyncMock = AsyncMock()
    chat_service.send_system_message = send_system_message

    out = await flow_system_command(
        {"message": "forbidden system"}, _container_request(player_obj, chat_service, UserManager()), "alice"
    )

    assert out == {"result": "You must be an admin to send system messages.", "category": MessageCategory.SYSTEM_ERROR}
    send_system_message.assert_not_awaited()
