# QT-23: QT-20c: Confirm only docs/qa-notes.md changes on the story branch

Status: saved in nCoder. Jira write pending (`jira:pending`): editJiraIssue rejected the `fields` argument on every attempt.

## Goal

The QT-20 reviewer gets a pull request that changes only `docs/qa-notes.md`, so the review is small and safe.

## Found in Jira

* QT-23 (this story, Subtask, To Do, unassigned, label ai-generated, 1 point, build order last): no comments and no issue links returned by the Jira read.
* QT-20 "Create a notes file listing the QA test stories" (Task, To Do): the parent by key and summary. The Jira read did not return the parent field, so the parent link is to be confirmed. Its criteria: `docs/qa-notes.md` exists, lists the tested story keys one per line, and no other files change.
* QT-21 "QT-20a: Create docs/qa-notes.md listing tested story keys" (Subtask, To Do, 2 points, build first). Sibling; creates the file.
* QT-22 "QT-20b: Keep docs/qa-notes.md keys unique and complete across runs" (Subtask, To Do, 2 points, build after QT-20a). Sibling; changes only the notes content.
* Related by JQL: no other overlap found. QT-11 "Add a hello note to README -QA" is unrelated.
* Conflicts: none. QT-20, QT-21, QT-22 and QT-23 all require that no other file changes.

## Found in Confluence

* CQL search on `QT-23`, `QT-20` and `qa-notes` returned one page: "Daily Standup - Minutes of Meeting Log | (Infra-Security) | nCoder.AI" (space NCA). It is a stand-up log template and does not mention this feature, so it settles nothing here.
* No Confluence page defines the notes file or the branch check. No Confluence space is chosen for this run, so no brief page was written.

## Found in code

* The local checkout `/workspace/stories/QT-23/git-pipeline-test` holds `README.md` only; there is no `docs/` folder and no `docs/qa-notes.md` in the working tree.
* The story branch `story/QT-23-qt-20c-confirm-only-docs-qa-notes-md-cha` did not resolve as a branch on GitHub, so the diff against `main` could not be read. The changed-file check is not yet verifiable.

## Acceptance criteria

* Given the story branch is complete, when `git diff --name-only main...story/QT-23-qt-20c-confirm-only-docs-qa-notes-md-cha` runs, then the output is exactly `docs/qa-notes.md`.
* Given the only change on the branch is an edit to `docs/qa-notes.md`, when the check runs, then it passes and the pull request is ready.
* Negative: given any other file would change (for example `README.md` or a file under `.github/`), when the check runs, then the check fails and the pull request is not ready.
* Boundary: given a file whose path differs only by case or folder (for example `docs/QA-notes.md` or `notes/docs/qa-notes.md`), when the check runs, then it fails.
* Boundary: given the branch has no changes against `main`, when the check runs, then it fails, because `docs/qa-notes.md` is not the changed file.
* Given a file is added, deleted or renamed on the branch, when the check runs, then it counts as a changed file.

## Assumptions

* The comparison is against the merge base (three-dot diff), so later commits on `main` do not count.
* An empty change set fails the check.
* Added, deleted and renamed files all count as changed files.
* QT-20 is the parent of QT-23 (inferred from the key and summary; the Jira parent field was not returned).
* QT-21 and QT-22 are on the story branch before this check runs (build order last).
* The check is a command run by the reviewer for the pull request. Wiring it into CI is out of scope.

## Open questions

* Should the check be wired into CI? Suggested: no for this story; pipeline or CI changes are out of scope.
* Should the same check run on the QT-20 pull request? Suggested: yes, the same command applies to any story branch.

## Out of scope

* The content of `docs/qa-notes.md` (QT-20a, QT-20b).
* Pipeline or CI changes.
* Any Confluence page.
* Jira fields other than this description.

## Original request

**Story:** As the team reviewing a QT-20 pull request, I want the change limited to the notes file, so that the review is small and safe.

**Acceptance criteria (Given/When/Then):**

* Given the change is complete, when the story branch is compared with `main`, then the only changed file is `docs/qa-notes.md`.
* Negative: given any other file would change, when the check runs, then the check fails and the pull request is not ready.

**Out of scope:** the content of the notes file (QT-20a, QT-20b); pipeline or CI changes.

**Points:** 1. **Build order:** last.

## nCoder links

* Story branch: story/QT-23-qt-20c-confirm-only-docs-qa-notes-md-cha (not found on GitHub at elaborate time)
* Pull request base: main
* Parent: QT-20 (to be confirmed)
* Sibling sub-tasks: QT-21, QT-22
* Confluence story brief: none (no Confluence space chosen for this run)
* Jira description write: pending (`jira:pending`)

---

Generated with nCoder (AI). Review before use.
