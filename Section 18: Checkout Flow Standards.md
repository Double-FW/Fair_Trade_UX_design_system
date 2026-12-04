# Section 18: Checkout Flow Standards

For platform-specific checks on these examples, see [web, iOS and Android pattern tests](Platform_Testing.md).

## Purpose

The checkout flow is the orchestration layer that connects:

- Basket Management
- Delivery Selection
- Order Verification
- Payment
- Order Confirmation
- into a single customer journey.

Customers enter checkout with a clear objective:

Complete a purchase successfully.

The checkout experience should:

- Reduce uncertainty
- Minimise effort
- Support recovery
- Maintain orientation
- Build confidence
A customer should never wonder:

- Where they are
- What step comes next
- What information is required
- Whether progress has been saved
- Whether mistakes can be corrected
The objective is:

Customers should be able to complete checkout confidently, efficiently and independently.


## Related Design Guide Phases

This section directly supports:

- [Phase 13: Define Basket Behaviour](Designing%20Audio-First%20Retail%20Experiences.md#phase-13-define-basket-behaviour)
- [Phase 18: Define Checkout Experiences](Designing%20Audio-First%20Retail%20Experiences.md#phase-18-define-checkout-experiences)
- [Phase 22: Define Order Confirmation](Designing%20Audio-First%20Retail%20Experiences.md#phase-22-define-order-confirmation)
- [Phase 19: Define Error Handling](Designing%20Audio-First%20Retail%20Experiences.md#phase-19-define-error-handling)
- [Phase 20: Define Retry Journeys](Designing%20Audio-First%20Retail%20Experiences.md#phase-20-define-retry-journeys)
- [Phase 21: Define Dynamic Announcements](Designing%20Audio-First%20Retail%20Experiences.md#phase-21-define-dynamic-announcements)

## Related Customer Journeys

This section applies to:

- Guest Checkout
- Authenticated Checkout
- Delivery Selection
- Collection Selection
- Payment
- Order Verification
- Purchase Completion

## Requirement

Checkout flows MUST communicate:

- Current step
- Remaining steps
- Completed steps
- Required information
- Validation errors
- Recovery options
- Purchase commitment
Customers MUST understand:

- Where they are
- What they have completed
- What remains to be completed
- What happens next
- throughout the entire checkout journey.


## Rationale

Checkout is frequently the highest abandonment point in retail experiences.

Common reasons include:

- Confusion
- Complexity
- Lost progress
- Unclear validation
- Unexpected costs
- Unclear next steps
- An accessible checkout should reduce these risks.


## Customer Goal

The customer should always understand:

- Current progress
- Current task
- Available actions
- Remaining effort
- Purchase commitment
- without relying on visual interpretation.


## Poor Implementation

```html
<button>
    Continue
</button>
```
Problems:

- Destination unknown
- Progress unclear
- Customer uncertainty increased

## Preferred Implementation

```html
<button>
    Continue to Delivery
</button>
```
Benefits:

- Action explicit
- Outcome explicit
- Reduces cognitive effort

## Reference Implementation

### Example checkout states

| State | Customer action and next step |
|---|---|
| Basket | Review items and start checkout. |
| Customer details | Continue as a guest or sign in where supported, then enter or verify contact details. |
| Delivery or collection | Choose the method and slot if applicable. |
| Payment method | Choose or prepare the payment method. Continue to review. |
| Review order | Check items, delivery and final total. The place-order action marks commitment. |
| Processing or verification | Complete provider verification if required and check the recorded result. |
| Outcome | Show the order or payment outcome actually recorded, with a safe recovery route. |

Payment method selection does not itself mark a purchase as complete. Use [Payment Standards](Section%2019%3A%20Payment%20Standards.md) for the states after commitment and [Order Confirmation Standards](Section%2020%3A%20Order%20Confirmation%20Standards.md) for confirmed and pending outcomes.

Checkout Page Example
```html
<main>

    <h1>
        Checkout
    </h1>

    <section>

        <h2>
            Customer Details
        </h2>

    </section>

</main>
```
Expected announcement:

Checkout. Heading level 1.

Customer Details. Heading level 2.

### Progress indicator

Show only the applicable checkout steps. Mark the current item with `aria-current="step"` and use meaningful completed-state labels where needed. This example assumes the customer is choosing a payment method in a delivery checkout.

```html
<nav aria-label="Checkout progress">
  <ol>
    <li>Customer details (complete)</li>
    <li>Delivery (complete)</li>
    <li aria-current="step">Payment method</li>
    <li>Review order</li>
  </ol>
</nav>
```

Use Collection in place of Delivery when applicable. If a validated edit changes the active step, update the indicator and orient the customer to that step.

Guest Checkout Standards
Customers SHOULD be allowed to complete checkout without creating an account unless a legitimate business requirement prevents it.

Example
```html
<button>
    Continue as Guest
</button>
```
Expected announcement:

Continue as Guest. Button.

Sign-In Option
```html
<button>
    Sign In
</button>
```
Customers should retain control over authentication decisions.


## Dynamic Behaviour Example


### Customer Action

Customer completes delivery step.


### System Behaviour

Checkout advances to payment.

HTML
```html
<div
    id="checkout-status"
    role="status"
>

</div>
```
JavaScript
```js
checkoutStatus.textContent =
    'Delivery details saved. Choose a payment method next.';
```

### Expected Outcome

Customer understands:

- Progress saved
- Delivery step complete
- Payment available

### Expected Announcement

Delivery details saved. Choose a payment method next.


## Live Region Example

Customers should receive updates as checkout progresses.

HTML
```html
<div
    id="checkout-status"
    role="status"
>

</div>
```
JavaScript
```js
checkoutStatus.textContent =
    'Payment method selected. Review your order.';
```

### Expected Announcement

Payment method selected. Review your order.

Validation Integration
Validation should support progress.

Example
```js
checkoutError.textContent =
    'Enter a valid postcode.';
```
Expected announcement:

Enter a valid postcode.


### Recovery

```js
checkoutError.textContent =
    'Enter a valid postcode, for example M1 1AA.';
```
Expected announcement:

Enter a valid postcode, for example M1 1AA.

Save Progress Standards
Where checkout supports persistence, customers should be informed.

Example
```js
checkoutStatus.textContent =
    'Checkout progress saved.';
```
Expected announcement:

Checkout progress saved.

Returning Customer Checkout
Returning customers should understand when information has been reused.

Example
```html
<p>
    Delivery address pre-filled from your account.
</p>
```
Expected announcement:

Delivery address pre-filled from your account.

Step Transition Standards
Transitions should feel predictable.

Preferred Sequence
Customer Details Saved

↓

Delivery Step Ready

↓

Payment Method Step Ready

↓

Review Order Ready

↓

Place Order and Pay
Customers should never be uncertain about progression.

Error Recovery Standards
Checkout should never create dead ends.

Example
```html
<a href="/delivery">
    Update Delivery Details
</a>
```
```html
<a href="/payment">
    Update Payment Method
</a>
```
Customers should always be able to correct mistakes.

Session Timeout Standards
Checkout sessions may expire.

Customers require warning.

Example
```js
checkoutWarning.textContent =
    'Your session will expire in 5 minutes.';
```
Expected announcement:

Your session will expire in 5 minutes.

Recovery Example
```js
checkoutWarning.textContent =
    'Session extended.';
```
Expected announcement:

Session extended.

Review Order Transition
The transition to review order should be explicit.

Example
```js
checkoutStatus.textContent =
    'Review your order before placing it.';
```
Expected announcement:

Review your order before placing it.

Final Purchase Commitment
Customers must understand when a financial transaction will occur.

Preferred
```html
<button>
    Place Order and Pay £37.80
</button>
```
Expected announcement:

Place Order and Pay £37.80.

Avoid
```html
<button>
    Finish
</button>
```
The outcome is unclear.

Mobile Checkout Standards
Mobile checkout SHOULD use a task-focused sequence.

Recommended:

Customer Details

↓

Delivery

↓

Payment

↓

Review Order

↓

Confirmation
Avoid long scrolling checkout pages where possible.


## Screen Reader Experience


### Entry

Expected announcement:

Checkout. Heading level 1.


### Navigation

Expected announcement:

Delivery. Current Step.


### Interaction

Customer completes step.

Expected announcement:

Delivery details saved.


### Success

Expected announcement:

Payment step ready.


### Error

Expected announcement:

Enter a valid postcode.


### Recovery

Expected announcement:

Enter a valid postcode, for example M1 1AA.


## Comparable experience across interaction modes

Visual presentation may communicate:

- Progress indicators
- Step transitions
- Validation messages
- Completion states
Screen reader customers should receive equivalent understanding through:

- Structure
- Progress announcements
- Status updates
- Explicit actions
- The communication method differs.

The customer outcome should not.

Checkout Flow Structure Standards
Recommended order:

Checkout

Progress Indicator

Customer Details

Delivery

Payment

Review Order

Place Order

Confirmation
This sequence supports customer confidence.


## Acceptance Criteria

Pass if:

- Current step identifiable.
- Progress understandable.
- Guest checkout available where appropriate.
- Validation integrated.
- Recovery possible.
- Session warnings communicated.
- Financial commitment explicit.
Fail if:

- Progress unclear.
- Current step unclear.
- Errors block recovery.
- Financial commitment hidden.
- Session expiry silent.

## Common Anti-Patterns

Forced Registration
Without legitimate business requirement.

Hidden Progress
Customers cannot determine checkout stage.

Unexpected Costs
Appearing late in checkout.

Dead-End Validation
Error presented without recovery.

Ambiguous Purchase Actions
Finish
instead of:

- Place Order and Pay £37.80
- Silent Session Expiry
- Progress lost unexpectedly.


## Testing Procedure


### Keyboard Test

Verify:

- Complete checkout without mouse.
- Progress reachable.
- Recovery possible.

### Screen Reader Test

Verify:

- Progress announced.
- Step changes announced.
- Validation announced.
- Completion announced.

### Mobile Screen Reader Test

Verify:

- Linear flow understandable.
- Step progression clear.
- Purchase action discoverable.

### Retail Scenario Test

Begin checkout.
Complete customer details.
Select delivery.
Enter payment.
Review order.
Recover from validation failure.
Complete purchase.
Pass if:

- Customer remains oriented.
- Progress understandable.
- Recovery available.
- Purchase commitment understood.

## WCAG 2.2 Mapping

Supports:

- 1.3.1 Info and Relationships
- 1.3.2 Meaningful Sequence
- 2.4.6 Headings and Labels
- 3.3.1 Error Identification
- 3.3.2 Labels or Instructions
- 3.3.4 Error Prevention
- 4.1.2 Name, Role, Value
- 4.1.3 Status Messages

## BBC Screen Reader UX Mapping

Supports:

- Checkout Experiences
- Progress Communication
- Dynamic Updates
- Recovery Design
- Announced Content
- UX Improvements

## Relationship to Later Sections

This section establishes the checkout orchestration model used throughout:

- Section 19: Payment Standards
- Section 20: Order Confirmation Standards
- Section 24: Session Management Standards
- All checkout flows MUST comply with the requirements defined in this section.
