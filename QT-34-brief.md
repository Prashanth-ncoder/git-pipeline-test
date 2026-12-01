# Story brief: QT-34 QT-32 story 2: Leave git-pipeline-test unchanged and deliver the result

Status: saved in nCoder. The write to the QT-34 Jira description failed (editJiraIssue rejected the `fields` argument three times), so this is `jira:pending`.

## Goal

A QA lead gets the calc.py analysis delivered while no file in the git-pipeline-test repository is edited, committed or pushed, so the explanation is safe to read and the code stays as it is.

## Found in Jira

* **QT-34** (this story): Subtask, To Do, unassigned, label ai-generated, no components. Parent is QT-32. The default issue read returned no comments field.
* **QT-32** (parent): "Explain calc.py and list its functions (no code changes)", Task, To Do. Conflict: QT-32 acceptance criterion 4 says the result is posted as a Jira comment or shown in nCoder. QT-34 says no Jira comment is posted by this story and the result goes into the QT-32 description. This brief follows QT-34 and names the conflict for the team to settle.
* **QT-33** "QT-32 story 1: List each calc.py function with its input and output types" (sibling Subtask, To Do): its output is the function list QT-34's negative case refers to. The list itself is not in Jira, so it is to be confirmed.
* **QT-14** "Make average([]) return 0 instead of raising ZeroDivisionError" (Task, To Do) and sub-task **QT-18** "Return 0 for average([]) in calc.py" (To Do): named by QT-34 as owners of any calc.py fix. QT-14 records that QT-13 (an earlier calc.py analysis) treats average([]) as a known failure, so QT-13 and QT-33 may conflict with QT-14. QT-13 was not read in this run.
* Related JQL (parent = QT-32 OR key in QT-14, QT-18, QT-33) returned QT-33 and QT-34 under QT-32. A broader text search was truncated and not re-run.

## Found in Confluence

None found for calc.py, git-pipeline-test or QT-34. The CQL search returned one unrelated page ("Release Notes | devnext-aws | 2026-12-01"). No Confluence space is chosen, so no page was written.

## Found in code

Code not checked. The GitHub repository genisis-technology-solutions/git-pipeline-test returns 404 through the connector, and branch qa/nonsf-review-1 cannot be resolved, so calc.py and blob a138d52 cannot be read. The local workspace holds only README.md, one line ("# git-pipeline-test"); calc.py is not present locally. The functions named in QT-33 (average(values), discount(price, percent)) are unverified.

## Acceptance criteria

1. Given the story is complete, when the git-pipeline-test repository is checked, then no file is edited, committed or pushed (check the local workspace with git status and the remote branch qa/nonsf-review-1 at blob a138d52).
2. Given the function list from QT-33 exists, when someone asks in this story for a code change, then the change is refused as out of scope and no file is changed. Negative case.
3. Given the story result, when QT-32 is read, then the result is in the QT-32 description and shown in nCoder, and no Jira comment is posted by this story.
4. Given the list is written, then it names the branch it was read from (qa/nonsf-review-1, blob a138d52). Boundary case: if the branch or blob cannot be read, the list says so and does not name a blob.
5. Given the repository is unreachable, when the story runs, then the result states "code not checked" and does not invent function names.

## Assumptions

* "The story result" means the QT-33 function list, delivered as text, not a code change.
* The local workspace is the only copy checked, because GitHub returns 404; blob a138d52 is taken from the story text and is not verified.
* This elaborate step writes only this brief; it does not write into QT-32.
* No Confluence page is written because no space is chosen.

## Open questions

* Does QT-32's comment requirement or QT-34's description-only requirement win? Suggested answer: QT-34 wins for this story; QT-32 is updated to match when the parent is closed.
* Is genisis-technology-solutions/git-pipeline-test reachable with the connector? Suggested answer: yes, grant access; criterion 1 cannot be completed without it.
* Does QT-13's analysis need updating after QT-14 merges? Suggested answer: yes, in its own story.

## Out of scope

* Writing or running tests.
* Creating the story branch or opening a pull request (develop step).
* Fixing calc.py or moving it to main (owned by QT-14 and QT-18).
* Editing any file in git-pipeline-test.
* Posting a Jira comment.

## nCoder links

* Parent: QT-32. Sibling: QT-33. Related: QT-14, QT-18.
* Story branch: story/QT-34-qt-32-story-2-leave-git-pipeline-test-un (not created here; develop step).
* Pull request base: main.
* Confluence page: none (no space chosen).
