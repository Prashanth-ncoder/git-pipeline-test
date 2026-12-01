## Goal
A shopper sees the correct order total with the applicable discounts (10% off orders over $100, and a flat $5 off for first-time buyers) applied before paying, and the total never goes below $0.

## Found in Jira
- QT-37 (this story, Task, To Do, no assignee, no labels, no components). No parent epic, no sub-tasks, no issue links returned.
- Related tickets: a JQL search of project QT for "discount" returned no other issues; no sibling stories found.
- Comments: not returned by the issue read, so none were checked. To be confirmed.

## Found in Confluence
None found. CQL search for "discount", "checkout" and "QT-37" returned 0 results.

## Found in code
The story repo (git-pipeline-test) contains only README.md, a title line. No discount, pricing, order or checkout code exists in it, so there is no current behaviour to preserve. The wider org code was not checked; to be confirmed.

## Acceptance criteria
1. Given a subtotal over $100, when the order total is calculated, then 10% is taken off the subtotal.
2. Given a subtotal of exactly $100, when the total is calculated, then no 10% discount applies (boundary: the rule is "over" $100).
3. Given a first-time buyer, when the total is calculated, then a flat $5 is taken off.
4. Given a subtotal over $100 and a first-time buyer, when the total is calculated, then 10% is taken off the subtotal first, then $5 is taken off the result.
5. Given no discount applies, when the total is calculated, then the total equals the subtotal.
6. Given a discounted amount that would take the total below $0 (for example a $3 subtotal for a first-time buyer), when the total is calculated, then the total is $0, never negative.
7. Given a subtotal of $0 or less, when the total is calculated, then the total is $0.
8. Given the existing test suite, when it runs, then all existing tests still pass.
9. Unit tests cover: no discount, each discount alone, both together, and a total that would go below $0.

## Assumptions
- "Subtotal" means the sum of line items before any discount or tax.
- "Over $100" is strictly greater than $100.00.
- "First-time buyer" means a customer with no previously completed order.
- Amounts are in USD, rounded to cents, with the 10% discount rounded to the nearest cent.
- Tax and shipping are not part of this calculation.
- The 10% discount is computed on the subtotal, not on the already reduced amount.

## Open questions
- Is the first-time-buyer check based on completed orders, or on any account activity? Suggested: completed orders only.
- Do the 10% and $5 apply before tax, and is tax calculated after the discounts? Suggested: yes, discounts first, tax after.
- Can the $5 apply to an order that the 10% has already reduced below $5? Suggested: yes, it floors at $0.

## Out of scope
- Discount codes, coupons, or admin configuration of discount rules.
- Tax, shipping, and payment processing changes.
- Showing discount line items in the checkout UI (only the correct total is in scope unless the team adds it).

## Original request
**Description:** As a shopper, I want my order total to apply the right discounts, so I see the correct price before I pay.

**Acceptance criteria:**
1. Orders over $100 get 10% off the subtotal.
2. First-time buyers get a flat $5 off.
3. When both apply, both are taken off, in that order (10% first, then $5).
4. The total is never below $0.
5. Unit tests cover: no discount, each discount alone, both together, and a total that would go below $0.
6. Existing tests still pass.

## nCoder links
- Story branch: story/QT-37-apply-order-discounts-at-checkout (pull request base: main)
- Confluence page: none (no Confluence space chosen for this run)
