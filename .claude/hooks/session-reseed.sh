#!/bin/bash
# SessionStart: remind Claude to re-seed project truth after compact/resume/clear.
# Wired in .claude/settings.json. Stdout becomes session context (Anthropic SessionStart contract).
# Keep fast — do not run tests or network here.
set -u

INPUT=$(cat || true)
SOURCE="unknown"
if command -v jq >/dev/null 2>&1; then
  SOURCE=$(printf '%s' "$INPUT" | jq -r '.source // "unknown"' 2>/dev/null || echo "unknown")
else
  SOURCE=$(printf '%s' "$INPUT" | tr -d '\n' | sed -n 's/.*"source"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p')
  SOURCE="${SOURCE:-unknown}"
fi

if [ "$SOURCE" = "compact" ]; then
  cat <<'EOF'
Context was compacted. Re-seed project truth before continuing:
@CLAUDE.md @ARCHITECTURE.md @.claude/PROJECT_STATE.md
Prefer surgical reads. Do not reload the whole repo.
EOF
else
  cat <<'EOF'
Session context check — keep these pointers loaded when relevant:
@CLAUDE.md @ARCHITECTURE.md @.claude/PROJECT_STATE.md
EOF
fi

exit 0
