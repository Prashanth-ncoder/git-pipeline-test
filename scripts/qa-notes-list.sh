#!/usr/bin/env bash
# Writes a list of story keys to docs/qa-notes.md, one per line (QT-22b).
# Only keys matching QT-<number> are kept; blank and free-text values are rejected silently.
# Usage: qa-notes-list.sh <notes-file> <key> [<key> ...]
set -euo pipefail

notes_file="${1:?usage: qa-notes-list.sh <notes-file> <key> [<key> ...]}"
shift

key_pattern='^[A-Z][A-Z0-9]+-[0-9]+$'

mkdir -p "$(dirname "$notes_file")"
: > "$notes_file"

for key in "$@"; do
  if [[ "$key" =~ $key_pattern ]]; then
    printf '%s\n' "$key" >> "$notes_file"
  fi
done
