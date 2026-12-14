"""The ORM ``Player`` is a table mapping: only ``server/models`` imports it (ADR-029 step 9e-10).

Runtime code reads players as ``PlayerSnapshot``. An ORM row is detached state the player registry does not see, so
importing the class outside ``models`` is how a second, stale copy of a player gets back into the game.
"""

from __future__ import annotations

import ast
from pathlib import Path

_SERVER_ROOT = Path(__file__).resolve().parents[3]
# Not runtime code: tests insert rows with the ORM, and the models package is where the mapping lives.
_EXEMPT = {"models", "tests", "graphify-out", "__pycache__"}
_PLAYER_MODULES = {"models", "models.player"}


def _imports_orm_player(source: str) -> bool:
    """True if ``source`` imports the name ``Player`` from the models package or its player module."""
    return any(
        isinstance(node, ast.ImportFrom)
        and (node.module or "").removeprefix("server.") in _PLAYER_MODULES
        and any(alias.name == "Player" for alias in node.names)
        for node in ast.walk(ast.parse(source))
    )


def test_the_check_recognises_every_way_of_importing_the_orm_player() -> None:
    assert _imports_orm_player("from ..models.player import Player")
    assert _imports_orm_player("from server.models import Player")
    assert _imports_orm_player("def f():\n    from server.models.player import Player, PlayerInventory")
    assert not _imports_orm_player("from server.models.player import PlayerInventory")
    assert not _imports_orm_player("from server.schemas.players.player import PlayerRead")


def test_no_runtime_module_imports_the_orm_player() -> None:
    sources = [
        path for path in _SERVER_ROOT.rglob("*.py") if not _EXEMPT.intersection(path.relative_to(_SERVER_ROOT).parts)
    ]
    assert len(sources) > 500, f"expected to scan the server package, found {len(sources)} files under {_SERVER_ROOT}"

    offenders = [
        path.relative_to(_SERVER_ROOT).as_posix()
        for path in sources
        if _imports_orm_player(path.read_text(encoding="utf-8"))
    ]

    assert offenders == []
