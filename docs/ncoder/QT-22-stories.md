# QT-22 stories: keep docs/qa-notes.md keys unique and complete

Source brief: QT-22 "QT-20b: Keep docs/qa-notes.md keys unique and complete across runs" (points 2, build order after QT-20a).
Persona: QA tester (the pipeline writes the file on the tester's behalf).

Assumption A1: QT-22 is itself a Jira Subtask, so Jira cannot nest new sub-tasks under it. The two stories below are proposed as sibling sub-tasks under the same parent as QT-22 (parent key not read; to be confirmed).
Assumption A2: the story key format is `QT-<number>` (for example QT-22); the brief does not define the pattern more tightly, so the pattern is QT- followed by digits.
Assumption A3: 100 story keys is the boundary the brief names; no larger volume is specified.

## Story 1: QT-22a, one entry per tested story key

**Story:** As a QA tester, I want each tested story key written to docs/qa-notes.md exactly once, so that the list of tested stories is never duplicated, including after a re-run.

**Acceptance criteria (Given/When/Then):**
- Given a story key QT-22 has been tested, when the pipeline writes it to docs/qa-notes.md, then the key appears exactly once in the file.
- Given the key is already in docs/qa-notes.md, when the pipeline runs again for the same key, then the file still contains that key exactly once and no line is added.
- Negative: given a story key that is already listed with different letter case, when the pipeline writes it, then no second line is added (duplicate check is on the exact key). Note: case rule to be confirmed.

**Out of scope:** creating the file (QT-20a); the changed-file check (QT-20c); pipeline or CI changes.

**Points:** 1.

### Storyboard: QT-22a
1. QA tester: runs the pipeline for QT-22. Sees: pipeline reports the key is being written. Next: system checks the file for the key.
2. System: key not present. Sees: key added as one line. Next: run ends with success. (criterion 1)
3. QA tester: re-runs the pipeline for QT-22. Sees: pipeline reports the key already recorded. Next: file unchanged. (criterion 2)
4. Unhappy path, duplicate with different case: system: key differs only by case. Sees: no second line added. (criterion 2 negative, case rule to be confirmed)

Not shown: none.

## Story 2: QT-22b, keep the notes file complete and clean

**Story:** As a QA tester, I want docs/qa-notes.md to list every tested story key on its own line and to reject values that are not story keys, so that the team can trust the list.

**Acceptance criteria (Given/When/Then):**
- Given docs/qa-notes.md lists 100 story keys, when it is read, then all 100 keys appear, one per line, in order of writing.
- Given a blank line is offered to the pipeline as a key, when the pipeline writes the file, then no blank line is added.
- Negative: given free text that is not a story key (for example "all tests passed"), when the pipeline writes the file, then that text is not added.

**Out of scope:** creating the file (QT-20a); the changed-file check (QT-20c); pipeline or CI changes.

**Points:** 1.

### Storyboard: QT-22b
1. QA tester: has 100 story keys recorded. Sees: file lists 100 lines, one key each. Next: read-back returns 100 keys. (criterion 1)
2. QA tester: submits a blank value. Sees: nothing added, file unchanged. (criterion 2)
3. QA tester: submits free text. Sees: rejected, not written, file unchanged. (criterion 3 negative)
4. Unhappy path, the pipeline reports an error for a rejected value and the run still records valid keys.

Not shown: none.

## Dependencies and build order
1. QT-20a creates docs/qa-notes.md (prerequisite for both stories).
2. QT-22a and QT-22b can then be built in either order; both change the same write path, so the same developer builds them together.

## Not in these stories
- Creating the file (QT-20a). Changed-file check (QT-20c). Pipeline or CI changes.
