# Section 19: Payment Standards

For platform-specific checks on these examples, see [web, iOS and Android pattern tests](Platform_Testing.md).

## Purpose

Payment is the most sensitive stage of the retail journey.

At this stage customers are asked to:

- Commit financially
- Trust the retailer
- Verify payment information
- Confirm purchase intent
- Payment experiences should reduce uncertainty and increase confidence.

Customers should always understand:

- How much they will pay
- How they will pay
- What happens next
- Whether payment succeeded
- How to recover if payment fails
The objective is:

Customers should be able to complete payment confidently, independently and securely.

Payment experiences should prioritise clarity over complexity.


## Related Design Guide Phases

This section directly supports:

- [Phase 16: Accessible Authentication Strategy](Designing%20Audio-First%20Retail%20Experiences.md#phase-16-accessible-authentication-strategy)
- [Phase 18: Define Checkout Experiences](Designing%20Audio-First%20Retail%20Experiences.md#phase-18-define-checkout-experiences)
- [Phase 22: Define Order Confirmation](Designing%20Audio-First%20Retail%20Experiences.md#phase-22-define-order-confirmation)
- [Phase 19: Define Error Handling](Designing%20Audio-First%20Retail%20Experiences.md#phase-19-define-error-handling)
- [Phase 20: Define Retry Journeys](Designing%20Audio-First%20Retail%20Experiences.md#phase-20-define-retry-journeys)
- [Phase 21: Define Dynamic Announcements](Designing%20Audio-First%20Retail%20Experiences.md#phase-21-define-dynamic-announcements)

## Related Customer Journeys

This section applies to:

- Card Payments
- Digital Wallets
- Payment Verification
- Payment Confirmation
- Payment Recovery
- One-Time Authentication
- Order Completion

## Requirement

Payment experiences MUST communicate:

- Payment method
- Payment amount
- Validation requirements
- Authentication requirements
- Processing status
- Success state
- Failure state
- Recovery options
Customers MUST understand:

- What they are paying
- How much they are paying
- Which payment method is selected
- Whether payment succeeded
- What to do if payment fails
- before and during payment processing.


## Rationale

Payment failures create significant customer frustration.

Customers should never need to guess:

- Whether payment was submitted
- Whether payment was successful
- Whether payment should be retried
- Whether money has been taken
- Confidence and transparency are essential.


## Customer Goal

The customer should always understand:

- Payment amount
- Selected payment method
- Processing state
- Outcome
- Recovery options
- without needing visual confirmation.


## Poor Implementation

```html
<button>
    Pay
</button>
```
Problems:

- Amount unclear
- Consequence unclear
- Commitment unclear

## Preferred Implementation

```html
<button>
    Place Order and Pay £37.80
</button>
```
Benefits:

- Amount visible
- Commitment explicit
- Outcome clear

## Reference Implementation

Payment Method Selection

Place the options in the host payment-method form. Submit distinct values for supported methods and verify on the server that the selected method is available for the current order. The card field fragments below describe semantics for a provider integration. Use an approved test provider and its own field implementation where it hosts payment entry.

```html
<fieldset>

    <legend>
        Payment Method
    </legend>

    <input
        id="card"
        type="radio"
        name="payment-method"
        value="card"
    >

    <label for="card">
        Credit or Debit Card
    </label>

    <input
        id="paypal"
        type="radio"
        name="payment-method"
        value="paypal"
    >

    <label for="paypal">
        PayPal
    </label>

</fieldset>
```
Expected announcement:

Payment Method. Group.

Credit or Debit Card. Radio button.

PayPal. Radio button.

Card Payment Fields
Customers should understand every field.

HTML
```html
<fieldset>

    <legend>
        Card Details
    </legend>

    <label for="card-name">
        Name on Card
    </label>

    <input
        id="card-name"
        autocomplete="cc-name"
    >

    <label for="card-number">
        Card Number
    </label>

    <input
        id="card-number"
        autocomplete="cc-number"
        inputmode="numeric"
    >

    <label for="expiry">
        Expiry Date
    </label>

    <input
        id="expiry"
        autocomplete="cc-exp"
    >

    <label for="security-code">
        Security Code
    </label>

    <input
        id="security-code"
        autocomplete="cc-csc"
        inputmode="numeric"
    >

</fieldset>
```
Expected Screen Reader Experience
Card Details. Group.

Name on Card. Edit text.

Card Number. Edit text.

Expiry Date. Edit text.

Security Code. Edit text.

Digital Wallet Standards
Digital wallet options should be presented consistently.

HTML
```html
<button>
    Pay with Apple Pay
</button>
```

```html
<button>
    Pay with Google Pay
</button>
```

```html
<button>
    Pay with PayPal
</button>
```
Expected announcement:

Pay with Apple Pay. Button.

Pay with Google Pay. Button.

Pay with PayPal. Button.

Payment Amount Standards
The amount being charged MUST always be visible.

HTML
```html
<section>

    <h2>
        Payment Summary
    </h2>

    <p>
        Total Amount £37.80
    </p>

</section>
```
Expected announcement:

Total Amount £37.80.


## Dynamic Behaviour Example


### Customer Action

Submit payment.


### System Behaviour

Payment processing begins.

HTML
```html
<div
    id="payment-status"
    role="status"
>

</div>
```
JavaScript
```js
paymentStatus.textContent =
    'Processing payment.';
```

### Expected Outcome

Customer understands:

- Payment submitted
- Processing underway
- Waiting for result

### Expected Announcement

Processing payment.


## Live Region Example

Payment outcomes require explicit communication.

HTML
```html
<div
    id="payment-status"
    role="status"
>

</div>
```
JavaScript
```js
paymentStatus.textContent =
    'Payment accepted.';
```

### Expected Announcement

Payment accepted.

### Payment and order outcomes

| Confirmed system state | Customer feedback and next action |
|---|---|
| Submitted or awaiting provider verification | Show processing or verification instructions. Keep the current attempt reference. |
| Outcome pending or unknown, including a timeout or lost response | Explain that the outcome is being checked. Offer a status route and support. Do not start or invite a new payment while the original attempt is unresolved. |
| Definitively declined or otherwise confirmed safe to retry | Explain the known outcome. Offer an eligible retry or another payment method. State that no charge occurred only when the payment provider confirms it. |
| Authorised or captured, with order creation pending | Explain the known payment state and that the order is still being checked. Provide status and support. Do not label the order confirmed. |
| Order recorded and confirmed | Show the order reference and describe payment and receipt status separately as confirmed by their respective systems. |

Check the provider result and the retailer's order record after refresh, reconnection or provider return. Preserve the attempt reference through the relevant handoffs. See [Order Confirmation Standards](Section%2020%3A%20Order%20Confirmation%20Standards.md) and [Retry Standards](Section%2023%3A%20Retry%20Standards.md).

### Provider verification and return

When the provider needs additional verification, explain the destination and why the person is leaving or changing context. For an embedded provider surface, give its frame a specific title such as “Verify your payment with your bank”. The provider must also expose usable labels, focus and errors inside its own surface. For a redirect, provide a predictable route back to the original attempt.

This field is a provider-side fragment for an example one-time code. Keep direct entry and paste available and use the host’s accessible verification route. Offer resend, expiry feedback and a supported alternative where applicable.

```html
<label for="verification-code">Verification code</label>
<input id="verification-code" name="verification-code" type="text"
       inputmode="numeric" autocomplete="one-time-code">
```

Check what happened after success, decline, cancellation, expiry and a lost response. Recover the recorded attempt on return and orient the customer to the new page heading or its updated status. While the original outcome is unresolved, link to [the payment status and support routes](Section%2023%3A%20Retry%20Standards.md) and keep a new attempt unavailable.

Payment Retry Standards
Offer an eligible retry only once the previous attempt has a confirmed outcome and a new attempt is safe. Communicate the new attempt clearly.

Example
```js
paymentStatus.textContent =
    'Retrying payment.';
```
Expected announcement:

Retrying payment.


### Success

```js
paymentStatus.textContent =
    'Payment accepted.';
```
Expected announcement:

Payment accepted.

Duplicate Payment Prevention
Customers should understand that payment is processing.

HTML
```html
<button
    disabled
>
    Processing Payment

</button>
```
Expected announcement:

Processing Payment.

This reduces accidental repeat activation. Also prevent unintended duplicate order and payment creation in the integration and reconcile delayed or missing responses. In a test environment, exercise double activation, refresh, provider return and a lost response. Keep status and support reachable while the purchase action is unavailable.

Payment Security Messaging
Customers benefit from reassurance.

Example
```html
<p>
    Payments are processed securely.
</p>
```
Expected announcement:

Payments are processed securely.

Avoid unnecessary technical detail.

Mobile Payment Standards
Mobile payment experiences SHOULD prioritise:

- Digital wallets
- Reduced typing
- Autofill
- Passkeys
- Stored payment methods
- Customers should not be forced into unnecessary manual entry.

Stored Payment Method Example
```html
<p>
    Visa ending 1234
</p>
```
Expected announcement:

Visa ending 1234.


## Screen Reader Experience


### Entry

Expected announcement:

Payment Method. Heading level 1.


### Navigation

Expected announcement:

Credit or Debit Card. Radio button.


### Interaction

Customer submits payment.

Expected announcement:

Processing payment.


### Success

Expected announcement:

Payment accepted.


### Error

Expected announcement:

Payment declined by your bank.


### Recovery

Expected announcement:

Choose another payment method or try again.


## Comparable experience across interaction modes

Visual presentation may communicate:

- Processing indicators
- Success messages
- Error states
- Payment branding
- Security messages
Screen reader customers should receive equivalent understanding through:

- Announcements
- Status messaging
- Explicit actions
- Recovery guidance
- The communication method differs.

The customer outcome should not.

Payment Structure Standards
Recommended order:

Payment Method

Payment Summary

Payment Details

Security Verification

Processing

Payment Result

Order Confirmation
This sequence supports customer confidence.


## Acceptance Criteria

Pass if:

- Payment method identifiable.
- Total amount available.
- Processing state announced.
- Success announced.
- Failure announced.
- Recovery supported.
- Verification understandable.
Fail if:

- Processing silent.
- Payment amount hidden.
- Failures unclear.
- Recovery unavailable.
- Duplicate submissions possible.

## Common Anti-Patterns

Ambiguous Payment Button
Submit
instead of:

- Place Order and Pay £37.80
- Silent Payment Processing
- Payment Failures Without Recovery
- Hidden Authentication Requirements
- Duplicate Payment Submission Risk
- Technical Error Language
- Transaction Error 4821
- instead of customer-focused messaging.


## Testing Procedure


### Keyboard Test

Verify:

- Complete payment possible.
- Payment methods selectable.
- Verification possible.

### Screen Reader Test

Verify:

- Payment amount announced.
- Processing announced.
- Success announced.
- Failures announced.
- Recovery understandable.

### Mobile Screen Reader Test

Verify:

- Digital wallets accessible.
- Stored payment methods understandable.
- Verification manageable.

### Retail Scenario Test

Select card payment.
Enter payment details.
Complete verification.
Trigger payment failure.
Recover.
Retry.
Complete payment.
Pass if:

- Customer understands every payment state.
- Recovery available.
- Purchase confidence maintained.

## WCAG 2.2 Mapping

Supports:

- 1.3.1 Info and Relationships
- 2.4.6 Headings and Labels
- 3.3.1 Error Identification
- 3.3.2 Labels or Instructions
- 3.3.4 Error Prevention
- 3.3.8 Accessible Authentication
- 4.1.2 Name, Role, Value
- 4.1.3 Status Messages

## BBC Screen Reader UX Mapping

Supports:

- Payment Experiences
- Dynamic Updates
- Recovery Design
- Announced Content
- Loading States
- UX Improvements

## Relationship to Later Sections

This section establishes the payment model used throughout:

- Section 20: Order Confirmation Standards
- Section 24: Session Management Standards
- All payment implementations MUST comply with the requirements defined in this section.
