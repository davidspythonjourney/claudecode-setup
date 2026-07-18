#!/bin/bash
# Hook triggered after Edit/Write operations to format files automatically.
# Uses ruff for Python, prettier for JS/TS/HTML/CSS, if available.
set -e

FILE_PATH="$1"
if [ -z "$FILE_PATH" ]; then
  FILE_PATH="$CLAUDE_LAST_MODIFIED_FILE"
fi

if [ -z "$FILE_PATH" ] || [ ! -f "$FILE_PATH" ]; then
  exit 0
fi

# Format Python files
if [[ "$FILE_PATH" == *.py ]]; then
  if command -v ruff &> /dev/null; then
    ruff format "$FILE_PATH" &>/dev/null || true
    ruff check --fix --select I "$FILE_PATH" &>/dev/null || true
  elif command -v black &> /dev/null; then
    black "$FILE_PATH" &>/dev/null || true
  fi
fi

# Format JS/TS/JSON/CSS/HTML
if [[ "$FILE_PATH" == *.js || "$FILE_PATH" == *.ts || "$FILE_PATH" == *.tsx || "$FILE_PATH" == *.jsx || "$FILE_PATH" == *.json || "$FILE_PATH" == *.html || "$FILE_PATH" == *.css ]]; then
  if command -v prettier &> /dev/null; then
    prettier --write "$FILE_PATH" &>/dev/null || true
  fi
fi

exit 0
