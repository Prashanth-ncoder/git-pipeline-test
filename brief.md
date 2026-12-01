# Story brief: QT-12 Add the hello line to the end of README.md

## Goal

The QA team sees the marker "Hello from QA - nCoder Jira test" as the last line of README.md in the story org repository, and no other file or line changes.

## Found in Jira

* QT-12 (this story): Subtask, To Do, unassigned, label `ai-generated`, 1 point. Acceptance criteria: last line exact with one line break; only README.md changed; re-run adds nothing; a file with no trailing newline gets the line on its own line.
* QT-11 "Add a hello note to README -QA" (parent, Task, To Do, assignee PrashanthBakarapu): same goal and same line. QT-11 has one comment (10037, design document link, artifact ast_e251d77a17110c69cecb49e0835e05cb, docs/ncoder/QT-11-design.md). That design document was not read for this brief.
* QT-12 has no issue links, remote links, attachments or other sub-tasks. A JQL search for README found QT-13, QT-14 and QT-19, which concern calc.py and are unrelated.
* Conflicts: none for this story. QT-11's brief names genisis-technology-solutions/git-pipeline-test as the target; QT-13's brief names the origin Prashanth-ncoder/git-pipeline-test. Which repository to change is an assumption (see below).
* Comments on QT-12: to be confirmed. The connector rejected the comment field selection, and the default read returned no comments.

## Found in Confluence

None found. A CQL search for `QT-12`, `QT-11` and `hello from QA` returned 0 pages. An earlier search for `README` returned 403 (not permitted to use Confluence), so that term was not re-checked. No Confluence space is named in this run, so no Confluence page was written.

## Found in code

Confirmed in code (README.md, workspace /workspace/stories/QT-12/git-pipeline-test): the file has one line, `# git-pipeline-test`, and it is the only README in the workspace. Whether the file ends with a trailing newline is to be confirmed, because the read did not show it. The story branch story/QT-12-add-the-hello-line-to-the-end-of-readme was not checked.

## Acceptance criteria

* Given README.md in the chosen repository, when the change is made, then its last line is exactly `Hello from QA - nCoder Jira test`, followed by a single line break.
* Given the change, when the diff is reviewed, then only README.md is changed and no other line of README.md is edited.
* Negative case: given a README.md that already ends with `Hello from QA - nCoder Jira test`, when the change is applied again, then the line is not added a second time and the file is unchanged.
* Boundary case: given a README.md with no trailing newline, when the line is added, then it sits on its own line at the end and the file ends with exactly one line break.
* Given the story branch, when it is compared with main, then only README.md differs.

## Assumptions

* The target is the README.md at the root of the repository.
* The repository is genisis-technology-solutions/git-pipeline-test, the story org named in the run. The origin Prashanth-ncoder/git-pipeline-test named in QT-13 is treated as a conflict and not used.
* The PR base is main; the story branch is story/QT-12-add-the-hello-line-to-the-end-of-readme.
* The line is added after the existing content with one line break. A blank line is added only if the file lacks a trailing newline and needs one to keep the marker on its own line.
* The quotes in the description are not part of the line.

## Open questions

* Is genisis-technology-solutions/git-pipeline-test the repository to change? Suggested answer: yes, the story org is named in the run.
* Does README.md already end with the marker on main? Suggested answer: no; the workspace copy has only the heading. Confirm when the branch is read.

## Out of scope

* Changes to any file other than README.md.
* Changes to README.md above the new line.
* Jira workflow, status or field changes beyond this description.
* Any Confluence page (no space is named).

## Stray comment

Comment 10042 was posted to QT-12 by mistake during this run, with placeholder text. A person must delete it; nCoder has no tool to remove it.
