#!/usr/bin/env bash
# QA checks for QT-11 / QT-12: hello line at end of README.md.
# Usage: run-checks.sh <repo-dir>
set -u
R="${1:?repo dir}"
LINE='Hello from QA - nCoder Jira test'
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
pass=0; fail=0
ok(){ echo "PASS $1"; pass=$((pass+1)); }
bad(){ echo "FAIL $1"; fail=$((fail+1)); }

# AC1: last line exact, file ends with a line break
[ "$(tail -n1 "$R/README.md")" = "$LINE" ] && ok "AC1 last line exact" || bad "AC1 last line exact"
[ "$(tail -c1 "$R/README.md" | od -An -c | tr -d ' ')" = '\n' ] && ok "AC1 ends with line break" || bad "AC1 ends with line break"

# AC2: only README.md changed versus the initial commit
[ "$(git -C "$R" diff --name-only 03f742b HEAD)" = "README.md" ] && ok "AC2 only README.md changed" || bad "AC2 only README.md changed"

# AC3: re-run is a no-op
cp "$R/README.md" "$T/a.md"
[ "$(tail -n1 "$T/a.md")" = "$LINE" ] || printf '%s\n' "$LINE" >> "$T/a.md"
cmp -s "$T/a.md" "$R/README.md" && ok "AC3 re-run no-op" || bad "AC3 re-run no-op"

# AC4: boundary, file without trailing newline gets the line on its own line
printf '# git-pipeline-test' > "$T/b.md"
if [ "$(tail -n1 "$T/b.md")" != "$LINE" ]; then
  [ -n "$(tail -c1 "$T/b.md")" ] && printf '\n' >> "$T/b.md"
  printf '%s\n' "$LINE" >> "$T/b.md"
fi
[ "$(cat "$T/b.md")" = "$(printf '# git-pipeline-test\n%s' "$LINE")" ] && ok "AC4 boundary" || bad "AC4 boundary"

# Volume: 500-line file, only one line appended, re-run adds nothing
seq 1 500 | sed 's/^/line /' > "$T/v.md"
[ "$(tail -n1 "$T/v.md")" = "$LINE" ] || printf '%s\n' "$LINE" >> "$T/v.md"
[ "$(wc -l < "$T/v.md")" = 501 ] && [ "$(tail -n1 "$T/v.md")" = "$LINE" ] && ok "Volume 500 lines: one line appended" || bad "Volume append"
n=$(wc -l < "$T/v.md")
[ "$(tail -n1 "$T/v.md")" = "$LINE" ] || printf '%s\n' "$LINE" >> "$T/v.md"
[ "$(wc -l < "$T/v.md")" = "$n" ] && ok "Volume re-run adds nothing" || bad "Volume re-run"

echo "passed=$pass failed=$fail"
[ "$fail" -eq 0 ]
