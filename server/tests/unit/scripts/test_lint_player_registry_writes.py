"""Unit tests for scripts/lint_player_registry_writes.py (ADR-029 step 9a).

The guard must catch a write procedure called outside the registry, pick up a new registry write without an edit to
the script, let the repository and the two lifecycle services through, and leave the real server/ tree clean.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from typing import Protocol, cast

PROJECT_ROOT = Path(__file__).resolve().parents[4]
SCRIPT_PATH = PROJECT_ROOT / "scripts" / "lint_player_registry_writes.py"

REGISTRY_FILE = (
    'UPDATE_ROW = text("CALL update_player_row(:player_id, :changes)")\nADD = text("SELECT add_player_effect(:id)")\n'
)
REGISTRY_READ = 'LOAD = text("SELECT get_player_lucidity_state(:id)")\n'


class _GuardModule(Protocol):
    """Typed surface of the loaded script, for the parts these tests exercise."""

    def registry_write_procedures(self, registry_sources: list[str]) -> frozenset[str]: ...
    def find_violations(self, rel: str, content: str, registry_writes: frozenset[str]) -> list[str]: ...
    def scan(self) -> list[str]: ...


def _load() -> _GuardModule:
    spec = importlib.util.spec_from_file_location("lint_player_registry_writes_for_tests", SCRIPT_PATH)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return cast(_GuardModule, cast(object, module))


def test_the_registry_writes_are_read_from_its_own_source_and_reads_are_left_out() -> None:
    guard = _load()

    writes = guard.registry_write_procedures([REGISTRY_FILE, REGISTRY_READ])

    assert writes == {"update_player_row", "add_player_effect"}


def test_a_registry_write_called_elsewhere_is_flagged_with_its_line() -> None:
    guard = _load()
    writes = guard.registry_write_procedures([REGISTRY_FILE])

    found = guard.find_violations("server/game/combat.py", 'x = 1\ntext("CALL update_player_row(:id)")\n', writes)

    assert found == [
        "server/game/combat.py:2: update_player_row() writes registry-owned rows; go through the player registry"
    ]


def test_the_registry_itself_and_comments_are_never_flagged() -> None:
    guard = _load()
    writes = guard.registry_write_procedures([REGISTRY_FILE])

    assert guard.find_violations("server/game/player_registry/player_row.py", REGISTRY_FILE, writes) == []
    assert guard.find_violations("server/game/x.py", "# CALL update_player_row(:id) is the registry's\n", writes) == []


def test_lifecycle_procedures_are_for_the_repository_only() -> None:
    guard = _load()
    sql = 'text("SELECT delete_player(:id)")\n'

    assert guard.find_violations("server/persistence/repositories/player_repository.py", sql, frozenset()) == []
    assert guard.find_violations("server/game/other.py", sql, frozenset()) == [
        "server/game/other.py:1: delete_player() is for the player repository only"
    ]


def test_repository_methods_may_only_be_called_by_creation_and_delete() -> None:
    guard = _load()

    creation = "server/game/player_creation_service.py"
    assert guard.find_violations(creation, "await self.persistence.save_player(x)\n", frozenset()) == []
    assert (
        guard.find_violations("server/game/player_service.py", "await persistence.soft_delete_player(x)\n", frozenset())
        == []
    )
    assert (
        guard.find_violations(
            "server/async_persistence.py", "return await self._player_repo.save_player(p)\n", frozenset()
        )
        == []
    )
    assert guard.find_violations("server/game/combat.py", "await self.persistence.save_player(x)\n", frozenset()) == [
        "server/game/combat.py:1: .save_player() is for server/game/player_creation_service.py only"
    ]


def test_a_service_method_of_the_same_name_is_not_a_repository_call() -> None:
    guard = _load()

    assert (
        guard.find_violations("server/api/players.py", "await player_service.delete_player(pid)\n", frozenset()) == []
    )
    assert guard.find_violations(
        "server/api/players.py", "await self.persistence.delete_player(pid)\n", frozenset()
    ) == ["server/api/players.py:1: .delete_player() is for server/game/player_service.py only"]


def test_the_real_server_tree_has_no_write_outside_the_registry() -> None:
    assert _load().scan() == []
