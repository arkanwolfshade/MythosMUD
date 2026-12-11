"""
Every call to an async `UserManager` method in production code must be awaited.

`UserManager.is_admin` is a coroutine function, but chat and admin code reached it through hand-written sync
Protocols and `MagicMock`s, so basedpyright and the unit tests never saw a missing `await`. A coroutine object is
truthy, so `if not user_manager.is_admin(id)` never denied anyone. This scan reads the source instead of running it,
so no mock can hide the mistake.
"""

import ast
import inspect
from collections.abc import Mapping
from pathlib import Path
from typing import cast

from server.services.user_manager import UserManager

_REPO_ROOT = Path(__file__).resolve().parents[4]
_SERVER_DIR = _REPO_ROOT / "server"
_ASYNC_NAMES = frozenset(
    name
    for name, member in cast(Mapping[str, object], vars(UserManager)).items()
    if inspect.iscoroutinefunction(member)
)
# Another class's sync method may share a name with a coroutine above; none does today. Listed here, with the
# class that owns it, if one ever does.
_SHARED_WITH_SYNC_METHODS: frozenset[str] = frozenset()


def _unawaited_calls(path: Path) -> list[str]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    awaited = {id(node.value) for node in ast.walk(tree) if isinstance(node, ast.Await)}
    return [
        f"{path.relative_to(_REPO_ROOT).as_posix()}:{node.lineno} .{node.func.attr}()"
        for node in ast.walk(tree)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and node.func.attr in _ASYNC_NAMES - _SHARED_WITH_SYNC_METHODS
        and id(node) not in awaited
    ]


def test_user_manager_has_async_admin_methods() -> None:
    """The scan is only meaningful while these are coroutines; this fails loudly if that changes."""
    assert {"is_admin", "add_admin", "remove_admin"} <= _ASYNC_NAMES


def test_every_async_user_manager_call_is_awaited() -> None:
    sources = [path for path in _SERVER_DIR.rglob("*.py") if "tests" not in path.relative_to(_SERVER_DIR).parts]
    assert len(sources) > 500, "the scan found almost no production files; check the path"
    unawaited = sorted(call for path in sources for call in _unawaited_calls(path))
    assert unawaited == [], "async UserManager methods called without await:\n" + "\n".join(unawaited)
