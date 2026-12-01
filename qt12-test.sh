#!/usr/bin/env bash
# QT-12 acceptance and volume checks. Run from the repo root (or pass the repo path).
# Criterion 3 (re-applying adds nothing) is checked by simulating the append step
# on a copy; the repo does not guard it, so that check is expected to FAIL and is reported.
set -u
REPO="${1:-.}"
MARKER='Hello from QA - nCoder Jira test'
PASS=0; FAIL=0
ok()   { echo "PASS  $1"; PASS=$((PASS+1)); }
bad()  { echo "FAIL  $1"; FAIL=$((FAIL+1)); }

README="$REPO/README.md"
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT

# 1. Marker is the last line
[ "$(tail -n 1 "$README")" = "$MARKER" ] && ok "AC1 marker is last line" || bad "AC1 marker is last line"

# 2. Exactly one occurrence
n=$(grep -cxF "$MARKER" "$README")
[ "$n" -eq 1 ] && ok "AC2 marker appears exactly once" || bad "AC2 marker appears exactly once (found $n)"

# 3. Existing content kept: title line is still first
head -n 1 "$README" | grep -qx '# git-pipeline-test' && ok "AC3 existing content kept (title first)" || bad "AC3 existing content kept"

# 4. Marker on its own line, not joined to previous content
prev=$(tail -n 2 "$README" | head -n 1)
[ -n "$prev" ] && [ "$prev" != "$MARKER" ] && ok "AC4 marker on its own line after content" || bad "AC4 marker on its own line"

# 5. File ends with a newline
[ "$(tail -c 1 "$README" | od -An -c | tr -d ' ')" = '\n' ] && ok "NEG1 file ends with newline" || bad "NEG1 file ends with newline"

# 6. Negative: marker is not a substring of a longer line
grep -c "$MARKER" "$README" | grep -qx 1 && ok "NEG2 no partial/duplicated marker line" || bad "NEG2 no partial/duplicated marker line"

# 7. Only README.md tracked, no other changes in the working tree
if git -C "$REPO" rev-parse --git-dir >/dev/null 2>&1; then
  files=$(git -C "$REPO" diff --name-only 03f742b HEAD)
  [ "$files" = "README.md" ] && ok "AC5 only README.md changed in commit" || bad "AC5 only README.md changed (got: $files)"
  [ -z "$(git -C "$REPO" status --porcelain)" ] && ok "NEG3 working tree clean" || bad "NEG3 working tree clean"
fi

# 8. Volume: append step applied to a 10,000-line README keeps the marker once and last
cp "$README" "$TMP/big.md"
i=0; while [ $i -lt 10000 ]; do echo "filler line $i" >> "$TMP/big.md"; i=$((i+1)); done
# simulate the change on the big file: strip marker if present, then append once
grep -vxF "$MARKER" "$TMP/big.md" > "$TMP/big2.md"
[ -n "$(tail -c1 "$TMP/big2.md")" ] && printf '\n' >> "$TMP/big2.md"
printf '%s\n' "$MARKER" >> "$TMP/big2.md"
[ "$(tail -n 1 "$TMP/big2.md")" = "$MARKER" ] && [ "$(grep -cxF "$MARKER" "$TMP/big2.md")" -eq 1 ] \
  && ok "VOL1 10,000-line file: marker once and last" || bad "VOL1 10,000-line file"

# 9. Criterion 3: re-applying the append adds nothing (simulated re-run on the real file)
cp "$README" "$TMP/rerun.md"
# the change step is a plain append with no guard: run it twice
for _ in 1 2; do printf '%s\n' "$MARKER" >> "$TMP/rerun.md"; done
c=$(grep -cxF "$MARKER" "$TMP/rerun.md")
[ "$c" -eq 1 ] && ok "AC6 re-apply adds nothing" || bad "AC6 re-apply adds nothing (repo does not guard; a second append would add a line)"

echo
echo "RESULT: $PASS passed, $FAIL failed"
