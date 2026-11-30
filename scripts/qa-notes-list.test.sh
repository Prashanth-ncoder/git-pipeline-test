#!/usr/bin/env bash
# Tests for scripts/qa-notes-list.sh (QT-22b: complete list, reject non-key values).
set -euo pipefail

here="$(cd "$(dirname "$0")" && pwd)"
script="$here/qa-notes-list.sh"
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

# Boundary: 100 keys are all present, one per line.
notes="$tmp/qa-notes.md"
keys=()
for i in $(seq 1 100); do keys+=("QT-$i"); done
"$script" "$notes" "${keys[@]}"
check "100 keys are all written" "100" "$(wc -l < "$notes" | tr -d ' ')"
check "100 keys are each on their own line" "100" "$(grep -c -E '^QT-[0-9]+$' "$notes")"

# Negative: blank and free-text values are not added.
"$script" "$notes" "" "some free text" "QT-7" "not a key"
check "blank and free text are not added" "QT-7" "$(paste -sd, "$notes")"

if [ "$fail" -ne 0 ]; then
  echo "qa-notes-list tests failed"
  exit 1
fi
echo "qa-notes-list tests passed"
