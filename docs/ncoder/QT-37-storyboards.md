# QT-37 storyboards

Parent: QT-37 Apply order discounts at checkout. Sub-tasks: QT-40, QT-39, QT-38.

All amounts are in USD, shown to the cent.

## QT-40: Apply 10% order discount over $100

```mermaid
flowchart LR
  A["Shopper: checks out with subtotal over $100 / sees total with 10% off"] --> B["System: calculates total / 10% taken off subtotal"]
  B --> C["Shopper: pays the reduced total"]
  A2["Shopper: checks out with subtotal exactly $100 / sees no 10% off"] --> B2["System: no discount applied"]
  A3["Shopper: checks out with subtotal $0 or less / sees total $0.00"] --> B3["System: no discount, total shown as $0.00, no error (assumption, to be confirmed by the BA)"]
```

Frames:
1. Shopper checks out with a $250.00 subtotal. Sees a $25.00 10% discount and a $225.00 total. Criteria: "Given a cart subtotal of $250.00, When the shopper checks out, Then a $25.00 discount is shown and the total is $225.00."
2. Shopper checks out with exactly $100.00. Sees no 10% discount. Criteria: "Given a cart subtotal of exactly $100.00, When the shopper checks out, Then no discount is shown (boundary)."
3. Shopper enters a $0 or negative subtotal (invalid input). Sees a $0.00 total with no discount. Criteria: "Given a cart subtotal of $0 or a negative amount, When the shopper checks out, Then the total is $0.00 with no discount and no error (negative)."
4. Batch test: 200 orders over $100 in one batch. Each order gets its own 10% discount. Criteria: "Given 200 orders over $100 in a batch, When the batch is processed, Then each order gets its own 10% discount (volume)."

Rounding: the 10% amount is rounded to the nearest cent, half up (assumption, to be confirmed by the BA). Examples: a $100.01 subtotal gives a $10.00 discount (10% of $100.01 is $10.001). A $100.05 subtotal gives a $10.01 discount (10% is $10.005, which rounds half up).

## QT-39: Apply $5 first-time buyer discount

```mermaid
flowchart LR
  A["Shopper: first order / sees $5 off"] --> B["System: calculates total / $5 taken off"]
  A2["Shopper: returning, one completed order / sees no $5 off"] --> B2["System: no first-time discount"]
  A3["Shopper: first order, subtotal $3.00 / sees total $0.00"] --> B3["System: $5 limited, total not negative"]
  A4["Shopper: purchase history unknown / sees total without $5 off"] --> B4["System: discount not applied, no error (assumption, to be confirmed by the BA)"]
```

Frames:
1. First-time buyer with no completed order. Sees $5.00 off. Criteria: "Given a customer with no previously completed order, When the customer checks out, Then $5.00 is taken off the total."
2. Returning buyer with one or more completed orders. Sees no first-time discount. Criteria: "Given a customer with one or more completed orders, When the customer checks out, Then no first-time discount is shown (negative)."
3. First-time buyer, $3.00 subtotal. Sees $0.00 total. Criteria: "Given a first-time buyer whose order subtotal is $3.00, When the customer checks out, Then the total is $0.00 (boundary)."
4. Purchase history cannot be read (unknown). Sees the total with no discount and no error. Criteria: "Given a customer whose purchase history is unknown, When the customer checks out, Then no $5.00 discount is shown and no error is raised (negative)."
5. Batch of 200 checkouts, mixed new and returning customers. Only new buyers get $5 off. Criteria: "Given 200 checkouts in a batch with mixed new and returning customers, When the batch is processed, Then only new buyers get $5.00 off (volume)."

Not shown: the order of the 10% and $5 discounts (QT-38).

## QT-38: Combine discounts in order and floor total at $0

```mermaid
flowchart LR
  A["Shopper: subtotal over $100 and first order / sees both discounts"] --> B["System: 10% off first, then $5 off"]
  B --> C["Shopper: sees final total"]
  A2["Shopper: discounts exceed total / sees total $0.00"] --> B2["System: floors total at $0"]
  A3["Shopper: no discount applies / sees subtotal"] --> B3["System: total equals subtotal"]
```

Frames:
1. First-time buyer, subtotal over $100. Sees 10% taken off the subtotal first, then $5 taken off the result. Worked example: a $250.00 subtotal gives $25.00 off, then $5.00 off, total $220.00. Criteria: "Given a subtotal over $100 and a first-time buyer, When the shopper checks out, Then 10% is taken off first, then $5.00, and the total is $220.00 for a $250.00 subtotal."
2. First-time buyer, subtotal of exactly $100.00. Sees no 10% discount, $5.00 off, total $95.00. Criteria: "Given a first-time buyer whose subtotal is exactly $100.00, When the shopper checks out, Then no 10% discount applies and $5.00 is taken off, for a total of $95.00 (boundary)."
3. Shopper, no discount applies. Sees total equal to the subtotal. Criteria: "Given no discount applies, When the shopper checks out, Then the total equals the subtotal."
4. Shopper with only one discount applying. Sees only that discount taken off. Criteria: "Given only the 10% discount applies, Then only the 10% is taken off; given only the $5 discount applies, Then only the $5 is taken off."
5. Shopper, discounts would take the total below $0. Sees $0.00. Criteria: "Given the discounts would take the total below $0, When the shopper checks out, Then the total is $0.00 (floor)."
6. Subtotal of $0 or less (invalid input). Sees $0.00. Criteria: "Given a subtotal of $0 or less, When the shopper checks out, Then the total is $0.00 with no error (negative, to be confirmed by the BA)."
7. Batch of 200 orders with varied subtotals. Each total matches its own rules. Criteria: "Given 200 orders with varied subtotals in a batch, When the batch is processed, Then each total follows its own order's rules (volume)."

Not shown: checkout screen layout and discount line items (out of scope in QT-38).

## Not shown (all stories)
- Checkout screen layout and discount line items (out of scope in QT-38).
- Tax and shipping (out of scope for this story; to be confirmed by the BA).

## Confluence
No Confluence space chosen for this run, so no page was written. The storyboards are stored here in the repository.
