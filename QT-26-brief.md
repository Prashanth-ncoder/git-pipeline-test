# Story brief: QT-26

## Goal
A developer calling a calc helper gets a TypeError naming the operation and the argument when the argument is not a finite number, so strings, NaN, Infinity and non-number values are never silently calculated.

## Found in Jira
- QT-26 (this story, Subtask, To Do): reject non-numeric and non-finite input in the calc helpers.
- QT-24 (parent, Task, To Do): Validate inputs in the calc helpers. Same rules; tests and README split into QT-27.
- QT-25 (QT-24-1, Subtask, To Do): named RangeError on division by zero. Sibling, out of scope here.
- QT-27 (QT-24-3, Subtask, To Do): unit tests, README error section, unchanged valid-input results.
- Linked issues: none (remote links empty).
- Conflicts: none in text. QT-26 uses TypeError; QT-25 uses RangeError, so the types stay distinct.
- Not read: comments and issue links on QT-26. The connector rejected every field selector for getJiraIssue.

## Found in Confluence
None found. CQL search for QT-24, QT-26 and "calc helper" returned 0 results. No Confluence space is chosen for this run, so no page was written.

## Found in code
Checked. The checkout at /workspace/stories/QT-26/git-pipeline-test holds only README.md (one-line title). No calc helper source exists here; the code graph is empty for this repo. Helper file path to be confirmed.

## Acceptance criteria
1. Given a calc helper is called with the string "5", when it runs, then it throws a TypeError that names the operation and the argument, and returns no value (no coercion).
2. Given a calc helper is called with NaN, Infinity or -Infinity, when it runs, then it throws a TypeError that names the operation and the argument.
3. Given a calc helper is called with null, undefined, a boolean or an object, when it runs, then it throws a TypeError that names the operation and the argument.
4. Given a calc helper is called with the empty string or the numeric string "0", when it runs, then it throws the same TypeError (no coercion of any string).
5. Given finite numbers including Number.MAX_VALUE and Number.MIN_VALUE, when the helper runs, then it is accepted and the result is unchanged.
6. Given -Number.MAX_VALUE and 0, when the helper runs, then they are accepted and the result is unchanged.
7. Given 1,000 valid calls in a loop, when they run, then every call is accepted with no added error.

## Assumptions
- The calc helpers are every exported calc function in the calc module; the file is not in the checkout, so the list is to be confirmed.
- Message format: `<operation>: <argument name> must be a finite number`. The story only requires that it names the operation and the argument.
- The type check runs before QT-25's division-by-zero check.
- Only the error type and message are new; valid-call results are unchanged.
- Tests and README belong to QT-27.

## Open questions
- Where is the calc helper source file? Suggested answer: the calc module in the repo source tree, on main before the develop stage.
- Does the message need fixed wording? Suggested answer: no; the format above is enough.

## Out of scope
- Division by zero (QT-24-1 / QT-25).
- Tests and README (QT-24-3 / QT-27).
- Coercing strings to numbers: strings are rejected, not converted.
- Changes to callers' error handling.

## nCoder links
- Story branch: story/QT-26-qt-24-2-reject-non-numeric-and-non-finit
- Pull request base: main
- Confluence page: none (no space chosen)
- Jira description: pending (write refused by connector; see step report)
