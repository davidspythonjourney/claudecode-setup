#!/bin/bash
# Verification hook: run detected test suites and block Stop on failure (exit 2).
# Wired from .claude/settings.json Stop matcher.
set -u

ROOT="${CLAUDE_PROJECT_DIR:-.}"
cd "$ROOT" || exit 0

failed=0
ran=0

run_pytest() {
  if command -v uv >/dev/null 2>&1 && [ -f pyproject.toml ]; then
    echo "Running Python tests via uv run pytest..."
    uv run pytest -q || failed=1
    ran=1
  elif command -v pytest >/dev/null 2>&1; then
    echo "Running Python tests via pytest..."
    pytest -q || failed=1
    ran=1
  fi
}

# True when package.json has a "jest" dependency version or a "jest" config object.
uses_jest() {
  [ -f package.json ] || return 1
  grep -Eq '"jest"\s*:\s*"' package.json && return 0
  grep -Eq '"jest"\s*:\s*\{' package.json && return 0
  return 1
}

if [ -f pytest.ini ] || [ -f conftest.py ] || ls tests/*.py >/dev/null 2>&1 || ls test_*.py >/dev/null 2>&1; then
  run_pytest
fi

if [ -f package.json ] && grep -q '"test"' package.json; then
  echo "Running JS/TS tests via npm test..."
  if uses_jest; then
    CI=true npm test -- --watchAll=false || failed=1
  else
    CI=true npm test || failed=1
  fi
  ran=1
fi

if [ "$ran" -eq 0 ]; then
  echo "No test suite detected; skipping verify-on-stop."
  exit 0
fi

if [ "$failed" -eq 1 ]; then
  echo "Tests failed — fix failing tests before stopping." >&2
  exit 2
fi

echo "Tests passed."
exit 0
