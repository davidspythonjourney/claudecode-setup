#!/bin/bash
# Optional lint helper. NOT wired in ship settings.json (format-only on edit).
# Wire under PostToolUse if you want lint on every Edit/Write.
# Uses ruff for Python, eslint for JS/TS, if available.
set -e

FILE_PATH="$1"
if [ -z "$FILE_PATH" ]; then
  FILE_PATH="$CLAUDE_LAST_MODIFIED_FILE"
fi

if [ -z "$FILE_PATH" ] || [ ! -f "$FILE_PATH" ]; then
  exit 0
fi

# Lint Python files
if [[ "$FILE_PATH" == *.py ]]; then
  if command -v ruff &> /dev/null; then
    ruff check "$FILE_PATH" || echo "⚠️ Ruff Lint warnings/errors found in $FILE_PATH"
  elif command -v flake8 &> /dev/null; then
    flake8 "$FILE_PATH" || echo "⚠️ Flake8 Lint warnings/errors found in $FILE_PATH"
  fi
fi

# Lint JS/TS
if [[ "$FILE_PATH" == *.js || "$FILE_PATH" == *.ts || "$FILE_PATH" == *.tsx || "$FILE_PATH" == *.jsx ]]; then
  if command -v eslint &> /dev/null; then
    eslint "$FILE_PATH" || echo "⚠️ ESLint warnings/errors found in $FILE_PATH"
  fi
fi

exit 0
