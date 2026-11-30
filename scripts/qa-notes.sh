#!/usr/bin/env bash
# Records tested story keys in docs/qa-notes.md (QT-22a: each key exactly once).
# Usage: qa-notes.sh <notes-file> <story-key>
set -euo pipefail

notes_file="${1:?usage: qa-notes.sh <notes-file> <story-key>}"
key="${2:-}"

mkdir -p "$(dirname "$notes_file")"
touch "$notes_file"

# Exact-line duplicate check: a key already listed is not written again.
if grep -Fxq -- "$key" "$notes_file"; then
  exit 0
fi

printf '%s\n' "$key" >> "$notes_file"
