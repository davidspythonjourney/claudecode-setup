#!/bin/bash
# Stop hook: runs when Claude Code exits.
# Checks for uncommitted changes and leaves a gentle terminal reminder.
set -e

if command -v git &>/dev/null && git rev-parse --is-inside-work-tree &>/dev/null; then
  STATUS=$(git status --porcelain 2>/dev/null)
  if [ -n "$STATUS" ]; then
    echo ""
    echo "⚠️  Claude Code: You have uncommitted changes in this repository!"
    echo "💡 Run 'git status' or 'git diff' to review before committing."
    echo ""
  fi
fi

exit 0
