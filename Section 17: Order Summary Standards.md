# Section 17: Order Summary Standards

For platform-specific checks on these examples, see [web, iOS and Android pattern tests](Platform_Testing.md).

## Purpose

The Order Summary is the final customer verification step before purchase commitment.

It exists to help customers:

- Confirm product selections
- Confirm quantities
- Confirm pricing
- Confirm discounts
- Confirm delivery arrangements
- Confirm payment choices
- Correct mistakes
- before entering a legally and financially significant transaction.

The Order Summary should function as a customer confidence checkpoint.

The objective is:

Customers should be able to confidently answer “Is this the order I intend to place?” before payment is submitted.

Order summaries should support verification rather than discovery.

No critical information should be introduced for the first time within the order summary.


## Related Design Guide Phases

This section directly supports:

- [Phase 18: Define Checkout Experiences](Designing%20Audio-First%20Retail%20Experiences.md#phase-18-define-checkout-experiences)
- [Phase 22: Define Order Confirmation](Designing%20Audio-First%20Retail%20Experiences.md#phase-22-define-order-confirmation)
- [Phase 19: Define Error Handling](Designing%20Audio-First%20Retail%20Experiences.md#phase-19-define-error-handling)
- [Phase 20: Define Retry Journeys](Designing%20Audio-First%20Retail%20Experiences.md#phase-20-define-retry-journeys)

## Related Customer Journeys

This section applies to:

- Basket Review
- Checkout
- Payment Preparation
- Delivery Verification
- Order Verification

## Requirement

Every order summary MUST communicate:

- Product selections
- Product quantities
- Product prices
- Promotions and discounts
- Delivery selection
- Delivery cost
- Payment method
- Final total
Customers MUST be able to:

- Review order details
- Correct mistakes
- Change selections
- Understand total cost
- before completing payment.


## Rationale

Errors discovered after payment frequently result in:

- Customer dissatisfaction
- Support requests
- Returns
- Refunds
- Order cancellations
- The order summary should reduce avoidable mistakes before payment commitment occurs.


## Customer Goal

The customer should always understand:

- What they are buying
- How much it costs
- How it will be delivered
- How they will pay
- What happens next
- without needing to revisit earlier checkout sections.


## Poor Implementation

```html
<section>

    <p>
        Total £42.80
    </p>

    <button>
        Pay
    </button>

</section>
```
Problems:

- Products not visible
- Delivery not visible
- Payment method not visible
- Verification impossible

## Preferred Implementation

```html
<section>

    <h1>
        Review Your Order
    </h1>

    <h2>
        Basket Items
    </h2>

    <h2>
        Delivery
    </h2>

    <h2>
        Payment
    </h2>

    <h2>
        Total
    </h2>

</section>
```
Benefits:

- Verification possible
- Structure clear
- Customer confidence increased

## Reference Implementation

Complete Order Summary Structure
```html
<main>

    <h1>
        Review Your Order
    </h1>

    <section>

        <h2>
            Basket Items
        </h2>

    </section>

    <section>

        <h2>
            Delivery Details
        </h2>

    </section>

    <section>

        <h2>
            Payment Method
        </h2>

    </section>

    <section>

        <h2>
            Order Total
        </h2>

    </section>

</main>
```
Basket Item Summary
```html
<article>

    <h3>
        Co-op Semi-Skimmed Milk
    </h3>

    <p>
        Quantity: 2
    </p>

    <p>
        £4.80
    </p>

</article>
```
Expected announcement:

Co-op Semi-Skimmed Milk. Heading level 3.

Quantity 2.

£4.80.

Basket Totals
Customers should understand how totals are calculated.

HTML
```html
<section>

    <h2>
        Cost Breakdown
    </h2>

    <p>
        Subtotal £37.81
    </p>

    <p>
        Delivery £4.99
    </p>

    <p>
        Discounts -£5.00
    </p>

    <p>
        Total £37.80
    </p>

</section>
```
Expected announcement:

Cost Breakdown.

Subtotal £37.81.

Delivery £4.99.

Discounts minus £5.00.

Total £37.80.

Delivery Summary
```html
<section>

    <h2>
        Delivery Details
    </h2>

    <p>
        Tuesday 10am to 12pm
    </p>

    <p>
        Delivery Cost £4.99
    </p>

</section>
```
Expected announcement:

Tuesday 10am to 12pm.

Delivery Cost £4.99.

Collection Summary
```html
<section>

    <h2>
        Collection Details
    </h2>

    <p>
        Hyde Town Centre Store
    </p>

    <p>
        Available after 2pm tomorrow.
    </p>

</section>
```
Expected announcement:

Hyde Town Centre Store.

Available after 2pm tomorrow.

Payment Summary
Sensitive payment information should be identifiable but protected.

HTML
```html
<section>

    <h2>
        Payment Method
    </h2>

    <p>
        Visa ending 1234
    </p>

</section>
```
Expected announcement:

Visa ending 1234.

Edit Links Standards

Carry valid choices through edits. Revalidate any affected stock, quantity, variant, delivery eligibility, slot, discount and final total before commitment. Show changed values and what needs reconfirmation. If a price or slot changes during submission, return to an updated review before accepting a fresh commitment.

Customers should be able to correct mistakes easily.

HTML
```html
<a href="/basket">
    Edit Basket
</a>
```

```html
<a href="/delivery">
    Edit Delivery
</a>
```

```html
<a href="/payment">
    Edit Payment Method
</a>
```
Expected announcement:

Edit Basket. Link.

Edit Delivery. Link.

Edit Payment Method. Link.


## Dynamic Behaviour Example


### Customer Action

Change delivery option.


### System Behaviour

Order total updates.

HTML
```html
<div
    id="summary-status"
    role="status"
>

</div>
```
JavaScript
```js
summaryStatus.textContent =
    'Order total updated to £42.80.';
```

### Expected Outcome

Customer understands:

- Cost changed
- Order summary updated
- Purchase value changed

### Expected Announcement

Order total updated to £42.80.


## Live Region Example

Order summaries should communicate meaningful cost changes.

HTML
```html
<div
    id="summary-status"
    role="status"
>

</div>
```
JavaScript
```js
summaryStatus.textContent =
    'Promotion applied. New total £37.80.';
```

### Expected Announcement

Promotion applied. New total £37.80.

Promotion Summary Standards
Customers should understand:

- What promotion was applied
- How much was saved
- HTML
```html
<section>

    <h2>
        Promotions
    </h2>

    <p>
        SAVE5 Applied
    </p>

    <p>
        £5.00 Discount
    </p>

</section>
```
Expected announcement:

SAVE5 Applied.

£5.00 Discount.

Stock Change Standards
Product availability may change before payment.

Example
```js
summaryStatus.textContent =
    'One item is no longer available. Review your basket before continuing.';
```
Expected feedback describes the item change and directs the customer to the visible Edit Basket action.

Submit Order Action
The financial consequence should be explicit.

Preferred
```html
<button>
    Place Order and Pay £37.80
</button>
```
Expected announcement:

Place Order and Pay £37.80. Button.

Avoid
```html
<button>
    Submit
</button>
```
The outcome is unclear.

Mobile Order Summary Example
Mobile order summaries SHOULD remain concise while preserving critical information.

Recommended order:

Basket Items

Delivery

Payment

Total

Place Order
The summary must still permit verification.


## Screen Reader Experience


### Entry

Expected announcement:

Review Your Order. Heading level 1.


### Navigation

Expected announcement:

Basket Items. Heading level 2.

Delivery Details. Heading level 2.

Payment Method. Heading level 2.


### Interaction

Customer reviews order.


### Success

Expected announcement:

Promotion applied. New total £37.80.


### Error

Expected announcement:

One item is no longer available.


### Recovery

Expected announcement:

Review basket before continuing.


## Comparable experience across interaction modes

Visual presentation may help customers review:

- Basket contents
- Delivery details
- Costs
- Payment method
- Discounts
Screen reader customers should receive equivalent understanding through:

- Structure
- Summaries
- Announcements
- Explicit pricing
- Editable sections
- The communication method differs.

The customer outcome should not.

Order Summary Structure Standards
Recommended order:

Review Your Order

Basket Items

Promotions

Delivery Details

Payment Method

Cost Breakdown

Order Total

Place Order
This sequence supports confident verification.


## Acceptance Criteria

Pass if:

- Basket review possible.
- Delivery review possible.
- Payment review possible.
- Total clearly identified.
- Promotions understandable.
- Edit actions available.
- Cost changes announced.
- Payment commitment explicit.
Fail if:

- Critical details omitted.
- Totals unclear.
- Payment method unavailable.
- Recovery impossible.
- Financial commitment hidden.

## Common Anti-Patterns

Total Presented Without Breakdown
Hidden Delivery Costs
Non-Editable Summary
Ambiguous Purchase Action
Submit
instead of:

- Place Order and Pay £37.80
- Promotion Effects Not Explained

## Testing Procedure


### Keyboard Test

Verify:

- Summary navigable.
- Edit links reachable.
- Purchase action accessible.

### Screen Reader Test

Verify:

- Basket information understandable.
- Delivery review understandable.
- Payment review understandable.
- Total identifiable.

### Mobile Screen Reader Test

Verify:

- Summary understandable.
- Totals clear.
- Purchase action discoverable.

### Retail Scenario Test

Review basket.
Review delivery.
Review payment method.
Apply promotion.
Trigger stock change.
Recover.
Complete purchase.
Pass if:

- Customer can confidently verify the order.
- Errors can be corrected.
- Financial commitment understood.

## WCAG 2.2 Mapping

Supports:

- 1.3.1 Info and Relationships
- 1.3.2 Meaningful Sequence
- 2.4.6 Headings and Labels
- 3.3.4 Error Prevention
- 4.1.2 Name, Role, Value
- 4.1.3 Status Messages

## BBC Screen Reader UX Mapping

Supports:

- Decision-Making Experiences
- Verification Experiences
- Dynamic Updates
- Recovery Design
- Announced Content
- UX Improvements

## Relationship to Later Sections

This section establishes the order review and verification model used throughout:

- Section 18: Checkout Flow Standards
- Section 19: Payment Standards
- Section 20: Order Confirmation Standards
- All order summaries MUST comply with the requirements defined in this section.
