#!/usr/bin/env bash
# Tests for scripts/qa-notes.sh (QT-22a: unique key writes, including re-runs).
set -euo pipefail

here="$(cd "$(dirname "$0")" && pwd)"
script="$here/qa-notes.sh"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
fail=0

check() { # check <name> <expected> <actual>
  if [ "$2" = "$3" ]; then
    echo "ok   - $1"
  else
    echo "FAIL - $1: expected [$2], got [$3]"
    fail=1
  fi
}

# AC1: a tested key appears exactly once.
notes="$tmp/qa-notes.md"
"$script" "$notes" "QT-22"
check "first write adds the key once" "1" "$(grep -c -x 'QT-22' "$notes")"

# AC2: a re-run with the same key adds nothing.
"$script" "$notes" "QT-22"
"$script" "$notes" "QT-22"
check "re-run keeps the key once" "1" "$(grep -c -x 'QT-22' "$notes")"
check "re-run leaves one line in total" "1" "$(wc -l < "$notes" | tr -d ' ')"

# Distinct keys are each written once, in order.
"$script" "$notes" "QT-23"
check "second key is added after the first" "QT-22,QT-23" "$(paste -sd, "$notes")"

if [ "$fail" -ne 0 ]; then
  echo "qa-notes tests failed"
  exit 1
fi
echo "qa-notes tests passed"
