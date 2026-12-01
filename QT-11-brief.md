## Goal

The QA team gets a visible marker that the nCoder Jira test ran: README.md ends with the line "Hello from QA - nCoder Jira test", and nothing else changes.

## Found in Jira

* QT-11 (this story, Task, To Do, reporter and assignee PrashanthBakarapu, priority Medium, no labels, no components). Project QT (QA-TEST). No parent epic. No issue links. No remote links.
* Sub-task QT-12 "Add the hello line to the end of README.md" (Subtask, To Do, label ai-generated, 1 point, no assignee): carries the story line, four Given/When/Then criteria and out of scope. Consistent with this brief.
* Comments: 10037 (design document link, artifact ast_e251d77a17110c69cecb49e0835e05cb, docs/ncoder/QT-11-design.md) and 10039 (design update). The comment text was not re-read in this step: the Jira read tool does not return comments.
* Related tickets by project JQL: QT-31 ("QT-27-B: Unit tests for the division-by-zero rule") is unrelated (calc helpers). No conflicts with QT-11.

## Found in Confluence

* CQL search "QT-11" OR "hello note" returned 0 pages. An earlier search on "README" returned 403 Forbidden. No Confluence space is named in the run: no page written, none published.

## Found in code

* Story branch story/QT-11-add-a-hello-note-to-readme-qa (base main, head 6518b1b, PR #18) changes only README.md. The workspace README.md reads "# git-pipeline-test" then "Hello from QA - nCoder Jira test".
* Repository: Prashanth-ncoder/git-pipeline-test. Repository impact of the design is to be confirmed (earlier GitHub lookup for nCoderAI/git-pipeline-test returned 404).

## Acceptance criteria

* Given README.md in the chosen repository, when the change is made, then its last line is exactly `Hello from QA - nCoder Jira test`, followed by a line break.
* Given the change, when the diff is reviewed, then only README.md is changed (no other file, no other line of README.md is edited).
* Negative case: given a README.md that already ends with this line, when the step runs again, then the line is not added a second time and no file changes.
* Boundary case: given a README.md with no trailing newline, when the line is added, then the line sits on its own line at the end and the file ends with a single line break.

## Assumptions

* The README.md at the root of the chosen repository is the target file.
* The line text is taken exactly from the description, without the surrounding quotes.
* The Jira summary says "QA" and the description says "from QA"; both are read as the same intent.
* The approver is PrashanthBakarapu (reporter and assignee).
* The repository is the workspace clone, Prashanth-ncoder/git-pipeline-test; base is main.
* No Confluence space is named, so no brief page is written.

## Open questions

* Should the line be added when README.md already contains it elsewhere? Suggested answer: no; add it only when it is not already the last line.
* Is the negative case automated? Suggested answer: a script-level check is enough for this README-only change.

## Out of scope

* Any change to files other than README.md.
* Any change to README.md content above the new line.
* Any change to Jira workflow, status or fields beyond this description.

## Original request

Summary: Add a hello note to README -QA

Add this line at the end of README.md:
"Hello from QA - nCoder Jira test"

Acceptance criteria:

* README.md ends with the line above
* No other file is changed

## nCoder links

* Story branch: story/QT-11-add-a-hello-note-to-readme-qa
* Pull request: https://github.com/Prashanth-ncoder/git-pipeline-test/pull/18
* Sub-task: QT-12 (https://ncoder.atlassian.net/browse/QT-12)
* Design document: docs/ncoder/QT-11-design.md (artifact ast_e251d77a17110c69cecb49e0835e05cb); linked from QT-11 as comment 10037
* Confluence story brief: none (no Confluence space named in the run)

---

Generated with nCoder (AI). Review before use.
