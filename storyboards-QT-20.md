# Storyboards: QT-20 sub-tasks

Persona: QA reviewer (the team member who reviews a QT-20 pull request). Stories are built in this order: QT-21 (first), QT-22 (after QT-21), QT-23 (last).

## QT-21: QT-20a, create docs/qa-notes.md listing tested story keys

Acceptance criteria shown: docs/qa-notes.md exists; each tested key sits on its own line; with no tested stories the file exists with no story keys.

```mermaid
flowchart LR
  A["Developer: runs the pipeline for a story<br/>sees the story key written to the file"] --> B["Reviewer: opens docs/qa-notes.md<br/>sees one key per line, no other line is a key"]
  B --> C["Reviewer: runs pipeline with no tested stories<br/>sees file exists, no keys, no placeholder"]
  A -. "file missing or unreadable" .-> D["Reviewer: sees the pipeline error, not a silent pass"]
```

Frames:
1. Developer does a pipeline run for story QT-20 and sees the key written. Criterion: file exists, key on its own line.
2. Reviewer opens the file and sees one key per line, no other line a key. Criterion: keys one per line only.
3. Reviewer runs the pipeline with no tested stories and sees a file with no keys and no placeholder. Criterion: negative case.
4. Unhappy path: file cannot be written; reviewer sees an error. Not an acceptance criterion; listed under "not shown".

## QT-22: QT-20b, keep docs/qa-notes.md keys unique and complete across runs

Criteria shown: a key appears once after a re-run; 100 keys all appear one per line; a non-key value (blank line, free text) is not added.

```mermaid
flowchart LR
  A["Developer: re-runs the pipeline for a tested story<br/>sees the key still appears once"] --> B["Reviewer: opens a file with 100 keys<br/>sees all 100, one per line"]
  B --> C["Developer: pipeline gets a blank line or free text<br/>sees it not added to the file"]
```

Frames:
1. Developer re-runs for an already tested story; reviewer sees the key once. Criterion: exactly once after a re-run.
2. Reviewer opens a file with 100 keys and sees all 100, one per line. Criterion: boundary at 100.
3. Developer's pipeline supplies a blank line or free text; reviewer sees it absent. Criterion: negative case.

## QT-23: QT-20c, confirm only docs/qa-notes.md changes on the story branch

Criteria shown: the diff against main has exactly docs/qa-notes.md; any other changed file fails the check and the pull request is not ready.

```mermaid
flowchart LR
  A["Developer: finishes QT-20 branch<br/>runs the changed-file check"] --> B{"Only docs/qa-notes.md changed?"}
  B -- "yes" --> C["Reviewer: sees check pass<br/>pull request is ready"]
  B -- "no, e.g. README.md" --> D["Reviewer: sees check fail<br/>pull request not ready"]
  B -- "no changes at all" --> E["Reviewer: sees check fail<br/>docs/qa-notes.md is not the changed file"]
```

Frames:
1. Developer finishes the branch and runs the check. Criterion: diff against main is exactly docs/qa-notes.md.
2. Reviewer sees the check pass and the pull request marked ready. Criterion: happy path.
3. Developer changed README.md too; reviewer sees the check fail and the pull request not ready. Criterion: negative case.
4. Branch with no change at all; reviewer sees the check fail. Criterion: boundary.

Not shown: the path-case and folder variants (docs/QA-notes.md, notes/docs/qa-notes.md) are in the Jira criteria as boundary examples; they fail the same way as frame 3.
