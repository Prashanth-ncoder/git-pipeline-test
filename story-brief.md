## Goal
A maintainer of the calc helpers gets unit tests for every validation rule and a README error section, so the error behaviour is verified and documented and valid-input results are proven unchanged.

## Found in Jira
- QT-27 (this story, Subtask of QT-24, To Do): requester's acceptance criteria (4 Given/When/Then). Labels: ai-generated. No remote links. Comments: NOT read; the comment field read was rejected by the tool three times (argument shape), so comments are to be confirmed.
- QT-24 (parent, Task, To Do): "Validate inputs in the calc helpers". Criteria: division by zero names the operation; non-numeric and non-finite input rejected; unit tests per rule; README describes the error behaviour; no behaviour change for valid input.
- QT-25 (QT-24-1, Subtask, To Do): division by zero throws an error naming the operation; 0/0 and -0 included; non-zero divisor unchanged. Says RangeError.
- QT-26 (QT-24-2, Subtask, To Do): non-numeric and non-finite input throws TypeError naming operation and argument; no coercion of "5"; finite numbers including MAX_VALUE and MIN_VALUE accepted unchanged.
- Conflict: QT-25 says RangeError for division by zero. The code in calc.py raises ZeroDivisionError("divide: division by zero"). QT-27 asks each error test to assert the error type, so the type named in the tests follows the code. QT-25 and QT-26 need an update (to be confirmed by the requester).
- Conflict: the QT-27 description lists the boundary values (0/0, -0, "5", NaN, Infinity, MAX_VALUE, MIN_VALUE); QT-24 lists no types.
- Related tickets by JQL: none other than the QT-24 family.

## Found in Confluence
None found. CQL search for "QT-24", "QT-27" and "calc helpers" returned 0 results. No Confluence space is chosen for this run, so no page is written.

## Found in code
- calc.py (checked out on story/QT-27-qt-24-3-unit-tests-readme-error-section, head f2233fe): divide(numerator, divisor), average(values), discount(price, percent). Validation helpers _require_finite_number and _require_finite_result.
  - divide: TypeError for non-numeric or non-finite arguments (type check is exact: int or float only, so bool and subclasses are rejected); ZeroDivisionError("divide: division by zero") for divisor 0, -0 or 0.0; OverflowError for an overflowing result.
  - average: empty list returns 0; TypeError for non-list/tuple input or a non-finite element; overflow in the sum falls back to element-wise averaging.
  - discount: TypeError for non-finite price or percent; OverflowError for an overflowing result.
  - Huge ints raise OverflowError "<op>: <name> is too large to be a finite number (overflow)".
- test_calc.py: 54 tests on the story branch; pytest 54 passed (test step).
- README.md: error section added on the story branch.
- Callers: not checked; no other module in the repository calls these helpers (repository holds four files).

## Acceptance criteria
1. Given the test suite runs, then at least one test exists for each rule in QT-25 and QT-26, including 0/0, -0, "5", NaN, Infinity, Number.MAX_VALUE and Number.MIN_VALUE.
2. Given the test suite runs, then each error test asserts the error type (ZeroDivisionError for division by zero, TypeError for input rules, OverflowError for overflow) and that the message names the operation.
3. Negative case: given a non-zero divisor, when divide runs, then it returns the same result as before the change and raises nothing.
4. Given valid finite inputs (negative, decimal, Number.MAX_VALUE, Number.MIN_VALUE), when the tests run, then results equal the expected values recorded before this change.
5. Boundary: given dividend 0 and divisor 0, -0 or 0.0, then ZeroDivisionError is raised; given divisor Number.MIN_VALUE (5e-324), then the result is returned.
6. Volume: given very large finite inputs whose result overflows, then OverflowError names the operation.
7. Given the README is read, then it lists each error case, its error type, the message format and one example.

## Assumptions
- Error types follow calc.py: ZeroDivisionError for division by zero, TypeError for non-numeric and non-finite input, OverflowError for overflow. The RangeError named in QT-25 is superseded.
- The README is the root README.md; the new section is added there.
- Test runner: pytest (no repository command saved; the scratch venv holds pytest 8.3.3).
- Valid-input baseline is recorded from the current code before any edit (QT-30 commit on the story branch).
- Comments on QT-27 are assumed to add nothing beyond the description, since they could not be read (decision: proceed, name the gap).

## Open questions
- Should QT-25 and QT-26 be corrected from RangeError to ZeroDivisionError? Suggested answer: yes, to match calc.py and the error type asserted by QT-27.
- Are the Jira comments on QT-27 relevant? Suggested answer: check once the comment field can be read.
- Which Confluence space should hold a brief page? Suggested answer: none for this run; no page is written.

## Out of scope
- New calc operations.
- Changes to callers or their error handling.
- UI.
- Coercing strings to numbers (QT-26 rejects them instead).

## Original request
Story: As a maintainer of the calc helpers, I want unit tests for every validation rule and a README error section, so that the error behaviour is verified and documented and valid-input results are proven unchanged.

Acceptance criteria:
* Given the test suite, when it runs, then there is at least one test per rule in QT-24-1 and QT-24-2, including 0/0, -0, "5", NaN, Infinity, Number.MAX_VALUE and Number.MIN_VALUE.
* Given the test suite, when it runs, then each error test asserts the error type and that the message names the operation.
* Given valid finite inputs (negative, decimal, MAX_VALUE, MIN_VALUE), when the tests run, then the results equal the expected values recorded before this change.
* Given the README, when read, then it lists each error case, its error type, the message format and one example.

Out of scope: new calc operations, changes to callers, UI.

Parent: QT-24.

## nCoder links
- Story branch: story/QT-27-qt-24-3-unit-tests-readme-error-section
- Pull request: https://github.com/Prashanth-ncoder/git-pipeline-test/pull/20
- Pull request base: main
- Confluence page: none (no space chosen)
