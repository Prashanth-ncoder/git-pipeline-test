## Story

As a QA tester, I want README.md to end with the line "Hello from QA - nCoder Jira test", so that the QA marker is visible in the repository and no other file changes.

## Acceptance criteria

* Given README.md in the chosen repository, when the change is made, then its last line is exactly `Hello from QA - nCoder Jira test`, followed by a single line break.
* Given the change, when the diff is reviewed, then only README.md is changed and no other line of README.md is edited.
* Negative case: given a README.md that already ends with `Hello from QA - nCoder Jira test`, when the change is applied again, then the line is not added a second time and the file is unchanged.
* Boundary case: given a README.md with no trailing newline, when the line is added, then it sits on its own line at the end and the file ends with exactly one line break.

## Out of scope

* Changes to any file other than README.md.
* Changes to README.md content above the new line.
* Jira workflow, status or field changes beyond this sub-task.

## Points

1 (single-line documentation change). Parent: QT-11.
