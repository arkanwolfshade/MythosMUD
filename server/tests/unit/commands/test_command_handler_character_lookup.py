"""The HTTP command handler resolves the selected character through the player registry (ADR-029 step 9b).

A command acts as the character named by ``character_id`` only when that character exists, is not deleted and belongs
to the signed-in account; the registry's view of the player is the one source for all three checks.
"""

from __future__ import annotations

import uuid
from types import SimpleNamespace
from typing import cast
from unittest.mock import AsyncMock, patch

import pytest
from fastapi import HTTPException, Request

from server.command_handler_unified import CommandRequest, handle_command
from server.models.user import User
from server.tests.fixtures.shared.player_registry import LucidityHarness, lucidity_registry

OWNER = uuid.uuid4()


def _user(user_id: uuid.UUID | str) -> User:
    """Duck-typed account: the handler reads ``id``, and ``username`` when no character is chosen."""
    return cast(User, cast(object, SimpleNamespace(id=user_id, username="ArkanWolfshade")))


def _request() -> Request:
    return cast(Request, cast(object, SimpleNamespace()))


def _harness(**row: object) -> tuple[uuid.UUID, LucidityHarness]:
    character_id = uuid.uuid4()
    columns: dict[str, object] = {"user_id": str(OWNER), "name": "Arkan_Lovecraft", "is_deleted": False, **row}
    return character_id, lucidity_registry({character_id: None}, row=columns)


@pytest.mark.asyncio
async def test_a_command_runs_as_the_selected_character() -> None:
    """A character named differently from the account (Arkan_Lovecraft vs ArkanWolfshade) is resolved by id."""
    character_id, harness = _harness()

    with (
        patch("server.command_handler_unified.get_container_player_registry", return_value=harness.registry),
        patch("server.command_handler_unified.process_command_unified", new_callable=AsyncMock) as process,
    ):
        process.return_value = {"result": "Logged out successfully"}
        _ = await handle_command(
            CommandRequest(command="logout", character_id=str(character_id)), _request(), _user(OWNER)
        )

    assert process.await_args is not None
    assert process.await_args.kwargs["player_name"] == "Arkan_Lovecraft"


@pytest.mark.asyncio
@pytest.mark.parametrize(
    ("character", "expected_status"),
    [
        ("not-a-uuid", 400),
        ("unknown", 404),
        ("deleted", 404),
        ("other-owner", 403),
    ],
)
async def test_unusable_characters_never_reach_the_command_pipeline(character: str, expected_status: int) -> None:
    """Unknown, deleted, malformed and other accounts' characters are refused before any command runs."""
    known_id, harness = _harness(
        **(
            {"is_deleted": True}
            if character == "deleted"
            else {"user_id": "someone-else"}
            if character == "other-owner"
            else {}
        )
    )
    character_id = character if character == "not-a-uuid" else str(uuid.uuid4() if character == "unknown" else known_id)

    with (
        patch("server.command_handler_unified.get_container_player_registry", return_value=harness.registry),
        patch("server.command_handler_unified.process_command_unified", new_callable=AsyncMock) as process,
        pytest.raises(HTTPException) as refused,
    ):
        _ = await handle_command(CommandRequest(command="logout", character_id=character_id), _request(), _user(OWNER))

    assert refused.value.status_code == expected_status
    process.assert_not_awaited()
