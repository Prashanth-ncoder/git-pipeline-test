## Goal

The QA team gets a visible marker that the nCoder Jira test ran: README.md ends with the line "Hello from QA - nCoder Jira test", and no other file changes.

## Found in Jira

* QT-12 (this story, Subtask, To Do, unassigned, label ai-generated, 1 point).
* Parent QT-11 "Add a hello note to README -QA" (Task, To Do, assignee PrashanthBakarapu). Its description holds the goal and the original request. It has a design-document comment (10037) linking docs/ncoder/QT-11-design.md; that comment could not be read through the connector.
* Sibling stories: none confirmed. The project-wide JQL search returned a result too large to read in this run; sibling and link checks are to be confirmed.
* Remote links on QT-12: none.
* Conflict: QT-11 names no repository. QT-13 names origin Prashanth-ncoder/git-pipeline-test; the story org is genisis-technology-solutions. Repository choice to be confirmed.

## Found in Confluence

* CQL search for "QT-12" or "hello from QA" returned 0 pages.
* Earlier search for "README" returned 403 (not permitted to use Confluence). Not re-checked.
* No Confluence space is named in the run, so no story brief page is written.

## Found in code

* Story branch story/QT-12-add-the-hello-line-to-the-end-of-readme holds commit 67e4ace on 03f742b. The commit adds a line break and the marker as the last line of README.md (2 insertions, 1 deletion, 1 file).
* The repository root holds only README.md. No build, test or CI config exists in it.
* The branch is not pushed. PR #13 (Prashanth-ncoder/git-pipeline-test, base main) has no checks reported.

## Acceptance criteria

* Given README.md in the chosen repository, when the change is made, then its last line is exactly `Hello from QA - nCoder Jira test`, followed by a single line break.
* Given the change, when the diff is reviewed, then only README.md is changed and no other line of README.md is edited.
* Negative case: given a README.md that already ends with `Hello from QA - nCoder Jira test`, when the change is applied again, then the line is not added a second time and the file is unchanged.
* Boundary case: given a README.md with no trailing newline, when the line is added, then it sits on its own line at the end and the file ends with exactly one line break.

## Assumptions

* README.md at the repository root is the target; no other README is named.
* The marker text is taken exactly from the description, without the quotes.
* The repository is assumed to be genisis-technology-solutions/git-pipeline-test (story org); to be confirmed. PR #13 was opened on Prashanth-ncoder/git-pipeline-test.
* QT-12 is the sub-task of QT-11; it is the only story in the brief.

## Open questions

* Which repository and base should be used? Suggested: genisis-technology-solutions/git-pipeline-test, base main.
* Should the line be added when README.md already has it elsewhere? Suggested: no; add it only when it is not already the last line.

## Out of scope

* Changes to any file other than README.md.
* Changes to README.md content above the new line.
* Jira workflow, status or field changes beyond this sub-task.

## nCoder links

* Story branch: story/QT-12-add-the-hello-line-to-the-end-of-readme (commit 67e4ace).
* Pull request: https://github.com/Prashanth-ncoder/git-pipeline-test/pull/13 (base main; CI reports no checks).
* Parent: QT-11 (design document docs/ncoder/QT-11-design.md, artifact ast_e251d77a17110c69cecb49e0835e05cb).
* Confluence story brief: none (no Confluence space named in the run).
