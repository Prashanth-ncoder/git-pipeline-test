#!/usr/bin/env bash
# QT-23 changed-file check tests. Each case builds a throwaway git repo with
# main and a story branch, then runs the check. Check rule: the output of
# `git diff --name-only main...HEAD` must be exactly docs/qa-notes.md.
set -u

check() {
  # $1 = repo dir. Passes only when the changed-file list is exactly docs/qa-notes.md.
  local out
  out=$(git -C "$1" diff --name-only main...HEAD) || return 1
  [ -n "$out" ] || return 1
  [ "$out" = "docs/qa-notes.md" ]
}

PASS=0; FAIL=0
ROOT=$(mktemp -d)
R=""

new_repo() {
  # sets R to a fresh repo: main (README.md, docs/qa-notes.md), then branch story
  R="$ROOT/$1"
  mkdir -p "$R/docs" && cd "$R" || exit 1
  git init -q -b main && git config user.email t@t && git config user.name t
  echo "# repo" > README.md && echo "QA" > docs/qa-notes.md
  git add -A && git commit -qm base
  git checkout -qb story
}

expect() {
  # $1 name, $2 expected (pass|fail); uses $R
  local got=fail
  check "$R" && got=pass
  if [ "$got" = "$2" ]; then PASS=$((PASS+1)); echo "ok   $1"; else FAIL=$((FAIL+1)); echo "FAIL $1 (expected $2, got $got)"; fi
}

# criteria 1, 2: only docs/qa-notes.md changed -> pass
new_repo only-notes; echo "key" >> docs/qa-notes.md; git commit -qam q; expect "only docs/qa-notes.md changed" pass

# criterion 3 (negative): README.md also changed -> fail
new_repo readme; echo "key" >> docs/qa-notes.md; echo x >> README.md; git commit -qam q; expect "README.md also changed" fail

# criterion 3 (negative): file under .github/ -> fail
new_repo github; echo "key" >> docs/qa-notes.md; mkdir -p .github && echo x > .github/ci.yml; git add -A; git commit -qm q; expect ".github file added" fail

# criterion 4 (boundary): case variant -> fail
new_repo case; git mv docs/qa-notes.md docs/QA-notes.md; git commit -qm q; expect "case variant docs/QA-notes.md" fail

# criterion 4 (boundary): folder variant -> fail
new_repo folder; mkdir -p notes/docs && echo k > notes/docs/qa-notes.md; git add -A; git commit -qm q; expect "folder variant notes/docs/qa-notes.md" fail

# criterion 5 (boundary): no changes against main -> fail
new_repo empty; git commit -q --allow-empty -m q; expect "no changes against main" fail

# criterion 6: added, deleted, renamed count as changed
new_repo added; echo x > extra.txt; git add -A; git commit -qm q; expect "added file counted" fail
new_repo deleted; git rm -q README.md; echo "key" >> docs/qa-notes.md; git commit -qam q; expect "deleted file counted" fail
new_repo renamed; git mv README.md READ.md; git commit -qm q; expect "renamed file counted" fail

# three-dot: a later commit on main does not count
new_repo later-main; echo "key" >> docs/qa-notes.md; git commit -qam q
git checkout -q main && echo later > other.txt && git add -A && git commit -qm later && git checkout -q story
expect "later main commit ignored (three-dot)" pass

# volume: 300 extra files plus the notes file -> fail, and all 301 are listed
new_repo volume; mkdir -p bulk; for i in $(seq 1 300); do echo $i > bulk/f$i.txt; done
echo "key" >> docs/qa-notes.md; git add -A; git commit -qm q
expect "volume 301 changed files" fail
n=$(git -C "$R" diff --name-only main...HEAD | wc -l)
if [ "$n" -eq 301 ]; then PASS=$((PASS+1)); echo "ok   volume lists all 301 files"; else FAIL=$((FAIL+1)); echo "FAIL volume lists $n files, expected 301"; fi

cd / && rm -rf "$ROOT"
echo "passed=$PASS failed=$FAIL"
[ "$FAIL" -eq 0 ]
