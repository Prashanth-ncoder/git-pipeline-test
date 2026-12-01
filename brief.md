## Goal
Developers and callers of the calc helpers get clear, consistent input validation: division by zero and non-numeric input fail loudly with a named operation, while valid input keeps today's results.

## Found in Jira
- QT-24 (this story, Task, To Do, unassigned, no components or labels): the only issue in project QT returned by the project search. No parent epic, sub-tasks, issue links or comments were returned by the connector, so none are known (to be confirmed).
- No related tickets found. KAN-136 (configurable DP sign reminder interval) matches only the word "validation"; it is in another project and does not touch the calc helpers.

## Found in Confluence
None found. Searches for QT-24, "calc helpers" and "division by zero" returned no page about calc helpers or input validation. No Confluence space is linked to this story.

## Found in code
Code not found in this checkout. The repo /workspace/stories/QT-24/git-pipeline-test contains only README.md (one line: "# git-pipeline-test"). Grep for calc, divide, division, NaN and Infinity returned no matches, and no source files (js, ts, py, java, cls) exist. Which file holds the calc helpers, and in which language, is to be confirmed.

## Acceptance criteria
1. **Division by zero throws a named error.** Given a calc helper divides by a divisor of 0 (or -0), when it is called, then it throws an error whose message names the operation (for example "divide"). Edge: 0/0 throws the same way.
2. **Non-numeric input is rejected.** Given an argument that is not a finite number (string such as "5", null, undefined, boolean, object, NaN, Infinity, -Infinity), when the helper is called, then it throws an error naming the operation and the offending argument, and returns no value. Negative case: "5" is rejected, not coerced.
3. **Valid input is unchanged.** Given finite numbers (negative, decimal, -0 as a dividend, Number.MAX_VALUE, Number.MIN_VALUE), when the helper is called, then the result is identical to the result before this change. Boundary: the largest and smallest finite values are accepted.
4. **README documents errors.** Given the README, then it lists each error case (division by zero, non-numeric input), the error type and message format, and an example.
5. **Unit tests cover each rule.** Given the test suite, then there is at least one test per rule in criteria 1 to 3, plus the edge cases above (0/0, -0, "5", NaN, Infinity, MAX_VALUE, MIN_VALUE), and each test asserts the error message or the returned value.

## Assumptions
- "Non-numeric" means typeof is not number, or Number.isFinite is false. Strings are rejected, not converted.
- Division by zero throws a RangeError; non-numeric input throws a TypeError; the message always starts with the operation name.
- Valid input means finite numbers only; NaN and Infinity count as non-numeric.
- Tests use the repo's existing test runner, to be confirmed once the code is found.

## Open questions
- Where are the calc helpers, and in what language? Suggested answer: they live on another branch or repo; confirm the path before build.
- Should division by zero use a custom error class or a plain Error? Suggested answer: RangeError, as in assumptions.
- Do existing callers catch errors from these helpers? Suggested answer: check callers before build; if any rely on NaN or Infinity results, flag them.

## Out of scope
- Changing results for valid input.
- Adding new calc operations.
- Coercing strings to numbers.
- Changing callers' error handling or UI.
- Confluence page: no space chosen for this story.

## Original request
* **Acceptance criteria:**

    1. Division by zero throws an error that names the operation.
    2. Non-numeric input (including `NaN` and `Infinity`) is rejected.
    3. Unit tests cover each rule, including edge cases.
    4. The README describes the error behavior.
    5. No behavior changes for valid input.

## nCoder links
- Story branch: story/QT-24-validate-inputs-in-the-calc-helpers (base: main)
- Confluence page: none (no space chosen)
- Jira description write: pending (see jira:pending)
