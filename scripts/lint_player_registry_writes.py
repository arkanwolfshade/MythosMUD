"""
Guard: only the player registry writes a player's rows (ADR-029 section 3.5, Enforcement; step 9a).

Two checks over server/ (tests and scripts excluded, as for lint_raw_sql_in_python.py):

1. Registry writes. Every write procedure the registry's parts call (a ``CALL`` or ``SELECT`` of an ``add_``,
   ``advance_``, ``delete_``, ``replace_``, ``update_`` or ``upsert_`` procedure in server/game/player_registry/) is
   read from that package, so a new part is covered without editing this file. Calling one anywhere else fails.
2. Character lifecycle writes. ``upsert_player``, ``delete_player`` and ``soft_delete_player`` may only be called
   from the player repository, and the persistence layer's ``save_player``, ``delete_player`` and
   ``soft_delete_player`` only from character creation and character delete. A call counts when its receiver on the
   same line names persistence or a repository, so ``PlayerService.delete_player`` is not mistaken for one.

Usage: python scripts/lint_player_registry_writes.py
Exit: 0 if server/ has no violation, 1 otherwise.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

EXCLUDED_DIR_PARTS = {"tests", "scripts", "graphify-out"}
REGISTRY_DIR = "server/game/player_registry/"
REPOSITORY_FILES = frozenset(
    {
        "server/persistence/repositories/player_repository.py",
        "server/persistence/repositories/player_repository_save.py",
    }
)
WRITE_VERBS = ("add_", "advance_", "delete_", "replace_", "update_", "upsert_")

# Procedures only the player repository calls: creating a character (an insert) and deleting one.
REPOSITORY_PROCEDURES = frozenset({"upsert_player", "delete_player", "soft_delete_player"})

# Repository methods and the files allowed to call them (definitions and delegates are not calls on an object).
METHOD_CALLERS: dict[str, frozenset[str]] = {
    "save_player": frozenset({"server/game/player_creation_service.py"}),
    "delete_player": frozenset({"server/game/player_service.py"}),
    "soft_delete_player": frozenset({"server/game/player_service.py"}),
}
METHOD_DEFINERS = ("server/async_persistence.py", "server/persistence/")

_PROCEDURE_CALL = re.compile(r"\b(?:CALL|SELECT|FROM)\s+(?:\w+\.)?([a-z_][a-z0-9_]*)\s*\(")


def _strip_comments(content: str) -> str:
    """Blank every ``#`` comment, keeping line structure so line numbers stay right."""
    return "\n".join(line.split("#", 1)[0] for line in content.splitlines())


def _line(content: str, offset: int) -> int:
    return content[:offset].count("\n") + 1


def _called_procedures(content: str) -> list[tuple[str, int]]:
    """(name, 1-based line) for every procedure call written as SQL text in ``content``."""
    stripped = _strip_comments(content)
    return [(m.group(1), _line(stripped, m.start())) for m in _PROCEDURE_CALL.finditer(stripped)]


def registry_write_procedures(registry_sources: list[str]) -> frozenset[str]:
    """The write procedures the registry's parts call, read from their source."""
    names = {name for source in registry_sources for name, _ in _called_procedures(source)}
    return frozenset(name for name in names if name.startswith(WRITE_VERBS))


def find_violations(rel: str, content: str, registry_writes: frozenset[str]) -> list[str]:
    """Violation messages for one file (``rel`` is its posix path from the project root)."""
    if rel.startswith(REGISTRY_DIR):
        return []
    found: list[str] = []
    for name, line in _called_procedures(content):
        if name in registry_writes:
            found.append(f"{rel}:{line}: {name}() writes registry-owned rows; go through the player registry")
        elif name in REPOSITORY_PROCEDURES and rel not in REPOSITORY_FILES:
            found.append(f"{rel}:{line}: {name}() is for the player repository only")
    if rel.startswith(METHOD_DEFINERS):
        return found
    stripped = _strip_comments(content)
    for method, allowed in METHOD_CALLERS.items():
        if rel in allowed:
            continue
        for match in re.finditer(rf"(?i:persistence|repo)[^\n]*?\.{method}\(", stripped):
            found.append(
                f"{rel}:{_line(stripped, match.start())}: .{method}() is for {', '.join(sorted(allowed))} only"
            )
    return found


def _server_files() -> list[Path]:
    return sorted(
        path
        for path in (PROJECT_ROOT / "server").rglob("*.py")
        if not set(path.relative_to(PROJECT_ROOT).parts) & EXCLUDED_DIR_PARTS
    )


def scan() -> list[str]:
    """Scan server/ for writes of a player's rows outside the registry. Returns violation messages."""
    files = _server_files()
    rels = {path: str(path.relative_to(PROJECT_ROOT)).replace("\\", "/") for path in files}
    sources = {path: path.read_text(encoding="utf-8", errors="replace") for path in files}
    registry_writes = registry_write_procedures(
        [src for path, src in sources.items() if rels[path].startswith(REGISTRY_DIR)]
    )
    violations: list[str] = []
    for path, content in sources.items():
        violations.extend(find_violations(rels[path], content, registry_writes))
    return violations


def main() -> int:
    """Run the guard and return 1 if any player write bypasses the registry."""
    violations = scan()
    for message in violations:
        print(message)
    if violations:
        print(f"\n{len(violations)} player write(s) outside the registry. See ADR-029 section 3.5.")
        return 1
    print("\nPlayer registry write guard: no writes outside the registry.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
