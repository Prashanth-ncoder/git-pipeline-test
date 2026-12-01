# P1 bugs for Jira

## Summary

| ID | Status | Area | Title |
| --- | --- | --- | --- |
| SEDE-801 | Fail | Story pipeline | Stages shown as done with missing work or no checks |
| SEDE-802 | Fail | Jira sub-tasks | Sub-tasks created as Stories under an Epic parent |
| SEDE-810 | Fail | Stories / Runs | Run on a finished story resumes the old session |
| SEDE-810 (extra) | Fail | Stories page | Finished story still shows as Running |
| SEDE-507 | Partly reproduced | Workspace save | Workspace says ready while work is unsaved; push refused |
| SEDE-779 | Partly reproduced | Stories bulk run | Bulk run starts with no confirmation |
| SEDE-798 | Partly reproduced | Stories list | Stories list does not name the waiting stage |
| SEDE-448 | Blocked | Connectors | Confluence Enterprise connector missing on devnext |
| SEDE-753 | Blocked | Connectors | GitHub Enterprise host and connector missing on devnext |

## SEDE-801: Stages shown as done with missing work or no checks

**Status:** Fail
**Area:** Story pipeline

**Steps**
1. Run QT-20 to the end
2. Check Develop and Check CI on PR #16
3. Run QT-24 and check Check CI on PR #17

**Expected:** A stage that did not build all its work, or has no checks, is not shown as done.

**Actual:** Both stages show done.

**Evidence:** Run ids ses_jira-QT-20 and ses_jira-QT-24; PR #16 and PR #17.

## SEDE-802: Sub-tasks created as Stories under an Epic parent

**Status:** Fail
**Area:** Jira sub-tasks

**Steps**
1. Run a story whose parent is an Epic (QT-5, QT-6)
2. Check the issues created in Jira

**Expected:** Sub-tasks are created as Subtask type under the parent, or the run stops with a clear error.

**Actual:** Jira refused Subtask under the Epic; the run created Stories (QT-7 to QT-10).

## SEDE-810: Run on a finished story resumes the old session

**Status:** Fail
**Area:** Stories / Runs

**Steps**
1. Select only QT-11 (Step 10 of 10: Close)
2. Click Run end to end once
3. Check the Runs tab

**Expected:** A new run starts, or a clear prompt says the earlier run will be reopened.

**Actual:** No new run record; the old QT-11 row changes to Running and its cost rises ($0.45 to $0.46).

## SEDE-810 (extra): Finished story still shows as Running

**Status:** Fail
**Area:** Stories page

**Steps**
1. Let QT-11 finish
2. Open the story page and the Stories list later

**Expected:** The story shows its finished or waiting state.

**Actual:** Story page shows Running; the list flips between Running and Needs you with no click.

## SEDE-507: Workspace says ready while work is unsaved; push refused

**Status:** Partly reproduced
**Area:** Workspace save

**Steps**
1. Open the Workspace on main
2. Read the status bar
3. Click Check push

**Expected:** Status matches unsaved work; push succeeds or shows a clear error.

**Actual:** Status shows ready with 2 unpushed commits; push refused for a non-feature branch.

## SEDE-779: Bulk run starts with no confirmation

**Status:** Partly reproduced
**Area:** Stories bulk run

**Steps**
1. Select QT-11 and QT-12
2. Click Run end to end once

**Expected:** A confirmation shows how many stories will run; a second click does not duplicate runs.

**Actual:** No confirmation; 2 runs started at once. Duplicate-click behaviour not yet tested.

## SEDE-798: Stories list does not name the waiting stage

**Status:** Partly reproduced
**Area:** Stories list

**Steps**
1. Open QT-11 (waiting)
2. Compare the story page with the list row

**Expected:** The list row names the waiting stage, e.g. Needs you: Develop.

**Actual:** Story page names the stage; the list row shows only Needs you.

## SEDE-448: Confluence Enterprise connector missing on devnext

**Status:** Blocked
**Area:** Connectors

**Expected:** A Confluence Enterprise option, with Jira Enterprise still working.

**Actual:** Devnext lists only GitHub, Jira Cloud and Notion.

## SEDE-753: GitHub Enterprise host and connector missing on devnext

**Status:** Blocked
**Area:** Connectors

**Expected:** A GitHub Enterprise host and connector for runs and repo connection.

**Actual:** Devnext has github.com only.
