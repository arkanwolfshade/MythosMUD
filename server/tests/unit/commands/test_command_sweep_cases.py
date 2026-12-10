"""The command sweep's case list covers every registered command (ADR-029 step 9e-7).

``client/tests/e2e/runtime/commands/command-sweep.spec.ts`` types one line per registered command into the live e2e
game and fails if the server logs an error for it. It reads ``command-sweep-cases.json``. These tests keep that file
honest: registering a command without adding a case (a line to type, or a skip with its reason) fails here, not
silently in the sweep.
"""

import json
from pathlib import Path
from typing import cast

import pytest

from server.commands.command_service import CommandService

CASES_FILE = (
    Path(__file__).resolve().parents[4]
    / "client"
    / "tests"
    / "e2e"
    / "runtime"
    / "commands"
    / "command-sweep-cases.json"
)


def _cases() -> list[dict[str, str]]:
    return cast(list[dict[str, str]], cast(object, json.loads(CASES_FILE.read_text(encoding="utf-8"))))


def test_every_registered_command_has_exactly_one_case() -> None:
    registered = set(CommandService().command_handlers)
    listed = [case["command"] for case in _cases()]

    assert sorted(registered - set(listed)) == [], "registered but missing from command-sweep-cases.json"
    assert sorted(set(listed) - registered) == [], "listed in command-sweep-cases.json but not registered"
    assert len(listed) == len(set(listed)), "a command appears twice"


@pytest.mark.parametrize("case", _cases(), ids=[case["command"] for case in _cases()])
def test_a_case_is_a_line_to_type_or_a_reason_to_skip(case: dict[str, str]) -> None:
    assert set(case) in ({"command", "line"}, {"command", "skip"}), case
    if "line" in case:
        assert case["line"].split()[0] == case["command"], "the line must invoke the command it is listed under"
    else:
        assert len(case["skip"]) >= 20, "a skip needs a reason"
