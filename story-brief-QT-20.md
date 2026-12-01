## Goal
The QA team and the pipeline get one notes file, `docs/qa-notes.md`, that lists the story keys the pipeline has tested, so the team can see what has been tested.

## Found in Jira
- QT-20 (this story, Task, To Do, Medium, reporter PrashanthBakarapu): the only issue found in project QT for this feature.
- Parent epic: none found (the issue has no parent field).
- Sub-tasks: none found.
- Linked issues: none found (no issue links returned).
- Comments: none returned by the Jira read; to be confirmed.
- Related tickets by JQL (project QT, summary words "QA test", "notes file", "qa-notes"): none found. No conflicts.

## Found in Confluence
None found. Searched CQL for "QT-20", "qa-notes" and "QA test stories": no page defines this feature. The three hits were unrelated (a daily stand-up log in space NCA and two KAN-89 change-control pages).

## Found in code
Checked in the workspace (`/workspace/stories/QT-20/git-pipeline-test`): the only file is `README.md`, which holds the title line `# git-pipeline-test`. No `docs/` folder exists. No code defines or calls a notes file. The GitHub repository `ncoder/git-pipeline-test` returned 404 through the GitHub connector, so the remote branch `story/QT-20-create-a-notes-file-listing-the-qa-test` could not be read.

## Acceptance criteria
1. **Given** the story branch is checked out, **when** the change is made, **then** a new file `docs/qa-notes.md` exists.
2. **Given** the pipeline has tested story keys, **when** `docs/qa-notes.md` is opened, **then** it lists each tested story key on its own line, and no other line is a story key.
3. **Given** a story key was tested, **when** it is written to the file, **then** it appears exactly once (no duplicate line on a re-run).
4. **Negative case:** **given** no story has been tested, **when** the file is written, **then** the file exists and contains no story keys (no placeholder key).
5. **Boundary case:** **given** the file lists 100 story keys, **when** it is read, **then** all 100 keys appear, one per line.
6. **Scope:** **given** the change is complete, **when** the branch is compared with `main`, **then** the only changed file is `docs/qa-notes.md`.

## Assumptions
- The notes file is plain markdown: one story key per line (for example `QT-20`), with no table and no other text.
- The file starts empty; the first pipeline run that tests QT-20 adds it.
- The file is created on the story branch; the pull request base is `main`.
- The story org is `genisis-technology-solutions`; no org metadata is in scope.
- No Confluence page is written: the run names no Confluence space.

## Open questions
- Which pipeline step appends the keys, and does it overwrite or append? Suggested answer: append, one key per run, skipping keys already listed.
- Which keys qualify? Suggested answer: any key matching `[A-Z]+-[0-9]+`.
- Is a `docs/` folder expected on `main`? Suggested answer: create it if absent.

## Out of scope
- Writing or running any automated test.
- Changing the pipeline, CI configuration or any file other than `docs/qa-notes.md`.
- Recording test results, pass or fail counts, or dates.
- Writing a Confluence page.

## Original request
* **Description:** _As a QA tester, I want a notes file that lists each test story, so that the team can see what the pipeline has tested._
  **Acceptance criteria:**
    1. A new file `docs/qa-notes.md` exists.
    2. It lists the story keys you tested, one per line.
    3. No other files change.

## nCoder links
- Story branch: `story/QT-20-create-a-notes-file-listing-the-qa-test` (base `main`)
- Story org: `genisis-technology-solutions`
- Confluence page: not written (no space chosen)
- Jira description: pending (editJiraIssue rejected the argument shape three times)
