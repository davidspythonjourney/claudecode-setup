#!/usr/bin/env python3
"""PreToolUse Bash guard for Claude Code.

Reads tool-call JSON on stdin. Denies destructive or high-risk patterns via
hookSpecificOutput.permissionDecision=deny (exit 0). Allow path: exit 0, no JSON.
"""
from __future__ import annotations

import json
import re
import sys

# (compiled pattern, reason shown to the agent)
DENY_PATTERNS: list[tuple[re.Pattern[str], str]] = [
    (re.compile(r"\bsudo\b"), "sudo is denied by project PreToolUse guard"),
    (re.compile(r"\brm\s+(-[a-zA-Z]*r|--recursive)"), "recursive rm is denied"),
    (re.compile(r"\brm\s+[^\n]*\s/(\s|$)"), "rm targeting filesystem root is denied"),
    (re.compile(r"\bgit\s+push\b[^\n]*(\s--force\b|\s-f\b)"), "git push --force is denied"),
    (re.compile(r"\bgit\s+reset\s+--hard\b"), "git reset --hard is denied"),
    (re.compile(r"\bgit\s+clean\b"), "git clean is denied"),
    (re.compile(r"\b(curl|wget)\b[^\n]*\|\s*(ba?sh|zsh|sh)\b"), "pipe-to-shell download is denied"),
    (re.compile(r"\b(ba?sh|zsh|sh)\s+-c\b"), "shell -c is denied; use explicit commands"),
    (re.compile(r"\beval\b"), "eval is denied"),
    (re.compile(r"\bchmod\b"), "chmod is denied by default; ask the user if required"),
    (re.compile(r"\bchown\b"), "chown is denied"),
    (re.compile(r"\b(shutdown|reboot|halt)\b"), "power control commands are denied"),
    (re.compile(r"\b(dd|mkfs|newfs|diskutil)\b"), "disk/format tools are denied"),
    (re.compile(r"\bkill(all)?\s+-9\b|\bpkill\b"), "force-kill process commands are denied"),
    (re.compile(r"\bscp\b"), "scp is denied by project PreToolUse guard"),
]


def deny(reason: str) -> None:
    print(
        json.dumps(
            {
                "hookSpecificOutput": {
                    "hookEventName": "PreToolUse",
                    "permissionDecision": "deny",
                    "permissionDecisionReason": reason,
                }
            }
        )
    )
    sys.exit(0)


def main() -> None:
    try:
        payload = json.load(sys.stdin)
    except json.JSONDecodeError:
        # Fail open on malformed stdin so hooks never brick the session.
        sys.exit(0)

    if payload.get("tool_name") != "Bash":
        sys.exit(0)

    tool_input = payload.get("tool_input") or {}
    command = tool_input.get("command") or ""
    if not command.strip():
        sys.exit(0)

    for pattern, reason in DENY_PATTERNS:
        if pattern.search(command):
            deny(reason)

    sys.exit(0)


if __name__ == "__main__":
    main()
