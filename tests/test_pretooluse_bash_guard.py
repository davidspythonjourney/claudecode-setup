"""Unit tests for PreToolUse Bash guard."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

GUARD = Path(__file__).resolve().parents[1] / ".claude" / "hooks" / "pretooluse-bash-guard.py"


def run_guard(payload: dict) -> tuple[int, str, str]:
    proc = subprocess.run(
        [sys.executable, str(GUARD)],
        input=json.dumps(payload),
        text=True,
        capture_output=True,
        check=False,
    )
    return proc.returncode, proc.stdout, proc.stderr


def test_allows_safe_pytest() -> None:
    code, stdout, _ = run_guard(
        {"tool_name": "Bash", "tool_input": {"command": "uv run pytest -q"}}
    )
    assert code == 0
    assert stdout.strip() == ""


def test_denies_sudo() -> None:
    code, stdout, _ = run_guard(
        {"tool_name": "Bash", "tool_input": {"command": "sudo apt install foo"}}
    )
    assert code == 0
    data = json.loads(stdout)
    assert data["hookSpecificOutput"]["permissionDecision"] == "deny"
    assert "sudo" in data["hookSpecificOutput"]["permissionDecisionReason"].lower()


def test_denies_force_push() -> None:
    code, stdout, _ = run_guard(
        {
            "tool_name": "Bash",
            "tool_input": {"command": "git push --force origin main"},
        }
    )
    assert code == 0
    data = json.loads(stdout)
    assert data["hookSpecificOutput"]["permissionDecision"] == "deny"


def test_ignores_non_bash_tools() -> None:
    code, stdout, _ = run_guard(
        {"tool_name": "Edit", "tool_input": {"file_path": "x.py"}}
    )
    assert code == 0
    assert stdout.strip() == ""
