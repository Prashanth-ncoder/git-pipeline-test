## Goal
A shopper sees the correct order total before paying: 10% off the subtotal for orders over $100, and a flat $5 off for first-time buyers, both applied in that order, with the total never below $0.

## Found in Jira
- QT-37 (this story, Task, To Do, no assignee, no components). No parent epic. Labels: none. Comments: the issue read returned none, so none were checked (to be confirmed).
- QT-38 "Combine discounts in order and floor total at $0" (Subtask, To Do, label ai-generated): both discounts in order, total floored at $0, invalid subtotal ($0 or less) gives $0.00, existing tests, 200-order batch.
- QT-39 "Apply $5 first-time buyer discount" (Subtask, To Do, label ai-generated): $5 flat for no completed order; no discount for returning buyers; $5 limited so total is $0.00 when subtotal is $3.00; unknown purchase history means no discount, no error; 200-checkout batch.
- QT-40 "Apply 10% order discount over $100" (Subtask, To Do, label ai-generated): 10% when subtotal is $100.01 or more; none at exactly $100.00; $250.00 gives $25.00 off; $0 or negative gives no discount; rounding to the cent; 200-order batch.
- Conflict: the QT-39 criterion for unknown purchase history (no record found means no discount, no error) is not in QT-37 and needs BA confirmation.
- Related tickets: a JQL search of project QT (parent, discount, checkout) was run; the result was too large to read in full, so related-ticket coverage is partial (to be confirmed).

## Found in Confluence
- None found. The CQL search for "discount", "QT-37" and title "checkout" returned 0 results. No Confluence space is chosen for this run, so no page was written.

## Found in code
- Repository Prashanth-ncoder/git-pipeline-test, branch story/QT-37-apply-order-discounts-at-checkout: README.md (title line only) and docs/ncoder/QT-37-storyboards.md. No discount, pricing, order or checkout code exists in the repository, so there is no current behaviour to preserve.
- The wider org code was not checked: to be confirmed.

## Acceptance criteria
1. Given a subtotal over $100.00, when the order total is calculated, then 10% of the subtotal is taken off.
2. Given a subtotal of exactly $100.00, when the order total is calculated, then no 10% discount applies (boundary, negative case).
3. Given a first-time buyer (no completed order), when the order total is calculated, then a flat $5.00 is taken off.
4. Given a returning buyer (one or more completed orders), when the order total is calculated, then no $5 discount applies (negative case).
5. Given a subtotal over $100.00 and a first-time buyer, when the order total is calculated, then 10% is taken off the subtotal first, then $5.00 is taken off the result.
6. Given no discount applies, when the order total is calculated, then the total equals the subtotal.
7. Given a discounted amount that would take the total below $0 (for example a $3.00 subtotal for a first-time buyer), when the order total is calculated, then the total is $0.00, never negative.
8. Given a subtotal of $0 or less (invalid input), when the order total is calculated, then no discount is applied and the total is $0.00, with no error.
9. Given a first-time buyer with unknown purchase history (no record found), when the order total is calculated, then the $5 discount is not applied and no error is shown (negative case; needs BA confirmation).
10. Given a batch of 200 orders with mixed subtotals and purchase history, when totals are calculated, then each total matches its own discount rules.
11. Given the existing test suite, when it runs, then all existing tests still pass.
12. Unit tests cover: no discount, each discount alone, both together, and a total that would go below $0.

## Assumptions
- Subtotal is the sum of pre-tax line items, before any discount.
- "Over $100" is strictly greater than $100.00.
- First-time buyer means no completed order; purchase history is read from completed orders only.
- 10% is applied before the $5 (story criterion 3).
- The total is floored at $0.00 after both discounts.
- Amounts are USD, rounded to the nearest cent, half up (BA to confirm).
- Tax and shipping are not part of this calculation and are taken after discounts (to be confirmed).
- Unknown purchase history means no $5 discount, with no error shown (QT-39).

## Open questions
- Does a first-time buyer count only completed orders, or any account activity? Suggested answer: completed orders only (as in QT-39).
- What happens when purchase history is unknown? Suggested answer: no $5 discount and no error (as in QT-39), with a note in the UAT plan.
- Is the rounding rule half up to the cent? Suggested answer: yes, to be confirmed by the BA.
- Are tax and shipping calculated after the discounts? Suggested answer: yes, discounts first, tax after.
- Are the comments on QT-37 holding decisions that change these rules? Suggested answer: check them; none were returned by the read.

## Out of scope
- Discount codes, coupons and admin configuration of discount rules.
- Tax, shipping and payment processing changes.
- Storage of discount lines on the order and the checkout screen layout (only the correct total is in scope).
- Changing the definition of a first-time buyer.
