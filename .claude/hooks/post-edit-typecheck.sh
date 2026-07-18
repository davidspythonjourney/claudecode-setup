#!/bin/bash
# Optional typecheck helper. NOT wired in ship settings.json (format-only on edit).
# Wire under PostToolUse if you want typecheck on every Edit/Write.
# Uses mypy for Python, tsc for TypeScript, if available.
set -e

FILE_PATH="$1"
if [ -z "$FILE_PATH" ]; then
  FILE_PATH="$CLAUDE_LAST_MODIFIED_FILE"
fi

if [ -z "$FILE_PATH" ] || [ ! -f "$FILE_PATH" ]; then
  exit 0
fi

# Typecheck Python files
if [[ "$FILE_PATH" == *.py ]]; then
  if command -v mypy &> /dev/null; then
    mypy "$FILE_PATH" || echo "⚠️ MyPy typechecking errors found in $FILE_PATH"
  fi
fi

# Typecheck TypeScript files
if [[ "$FILE_PATH" == *.ts || "$FILE_PATH" == *.tsx ]]; then
  if command -v tsc &> /dev/null; then
    tsc --noEmit "$FILE_PATH" || echo "⚠️ TypeScript typechecking errors found in $FILE_PATH"
  fi
fi

exit 0
