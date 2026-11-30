## Goal

The QA team can trust `docs/qa-notes.md` across pipeline runs: each tested story key appears exactly once, all keys are present when the file grows to 100 keys, and values that are not story keys are never added.

## Found in Jira

* **QT-22** (this story, Subtask, To Do, reporter PrashanthBakarapu, unassigned, label ai-generated): Given/When/Then criteria, out of scope (QT-20a file creation, QT-20c changed-file check, pipeline or CI changes), points 2, build order after QT-20a. No comments.
* **Parent**: to be confirmed. The Jira response for QT-22 did not return a parent field. QT-20 ("Create a notes file listing the QA test stories", Task, To Do) is the likely parent from the "QT-20b" name.
* **QT-20** (Task, To Do): `docs/qa-notes.md` exists, lists the tested story keys one per line, no other files change.
* **QT-21** (QT-20a, Subtask, To Do): creates `docs/qa-notes.md`, one key per line, points 2, build order first. QT-22 depends on it.
* **QT-23** (QT-20c, Subtask, To Do): changed-file check, only `docs/qa-notes.md` changes against `main`, points 1, build order last. Out of scope here.
* Issue links, remote links, attachments: none returned.
* Conflicts: none found. QT-22 and QT-21 name the same file and format, so the one-key-per-line rule must stay the same.

## Found in Confluence

* None found. CQL search on "QT-22", "qa-notes" and "QT-20" returned one page, "Daily Standup - Minutes of Meeting Log | (Infra-Security) | nCoder.AI" (id 14647337, space NCA). It mentions no QA notes file or story keys, so it settles nothing for this story.
* No Confluence space is named in this run, so no brief page was written.

## Found in code

* Code not checked for this file. The local clone is on branch `story/QT-22-qt-20b-keep-docs-qa-notes-md-keys-unique` (per `.git/HEAD`), but it has only `README.md` (one line, `# git-pipeline-test`) and no `docs/` folder, so `docs/qa-notes.md` does not exist yet.
* The GitHub connector could not read the repository: `genisis-technology-solutions/git-pipeline-test` returned 404, and `Prashanth-ncoder/git-pipeline-test` had no `docs/qa-notes.md` on the story branch.
* Result: no key-handling code exists yet; QT-21 has not created the file.

## Acceptance criteria

* Given a story key was tested, when it is written to `docs/qa-notes.md`, then it appears exactly once in the file, including after a re-run of the pipeline.
* Given the file already contains a story key, when the same key is written again, then the file still contains that key exactly once and no line is duplicated.
* Boundary: given the file lists 100 story keys, when it is read, then all 100 keys appear, one per line, with no key missing and none duplicated.
* Negative: given a value that is not a story key (for example a blank line or free text), when the pipeline writes the file, then that value is not added as a line.

## Assumptions

* A story key is a Jira key of the QT project, such as `QT-22`.
* Duplicate handling keeps the first occurrence of a key and drops later ones; the order of the remaining keys is kept as written.
* The file format is set by QT-21: one key per line, no other text.
* A blank line or free text is rejected silently, because the story only says the value is not added.
* No code, test or pipeline file changes beyond `docs/qa-notes.md` handling.

## Open questions

* Is the parent of QT-22 QT-20? Suggested answer: yes; confirm in the Jira parent field.
* Should a key that was tested earlier but removed from the pipeline stay in the file? Suggested answer: yes, the file lists what was tested; no removal rule is in scope.
* What is the exact story key pattern? Suggested answer: `^[A-Z][A-Z0-9]+-[0-9]+$`, which matches `QT-22`; confirm with the team before the test is written.

## Out of scope

* Creating `docs/qa-notes.md` itself (QT-20a, QT-21).
* The changed-file check that only `docs/qa-notes.md` changes (QT-20c, QT-23).
* Pipeline or CI changes.
* Any Confluence page.

## Original request

Summary: QT-20b: Keep docs/qa-notes.md keys unique and complete across runs

**Story:** As a QA tester, I want the notes file to stay correct across pipeline runs, so that the team can trust the list of tested stories.

**Acceptance criteria (Given/When/Then):**

* Given a story key was tested, when it is written to `docs/qa-notes.md`, then it appears exactly once, also after a re-run.
* Boundary: given the file lists 100 story keys, when it is read, then all 100 keys appear, one per line.
* Negative: given a value that is not a story key (for example a blank line or free text), when the pipeline writes the file, then that value is not added.

**Out of scope:** creating the file itself (QT-20a); the changed-file check (QT-20c); pipeline or CI changes.

**Points:** 2. **Build order:** after QT-20a.

## nCoder links

* Story branch: story/QT-22-qt-20b-keep-docs-qa-notes-md-keys-unique
* Parent story: QT-20 (https://ncoder.atlassian.net/browse/QT-20), to be confirmed
* Predecessor: QT-21 (https://ncoder.atlassian.net/browse/QT-21)
* Confluence story brief: none (no Confluence space named in the run)

---

Generated with nCoder (AI). Review before use.
