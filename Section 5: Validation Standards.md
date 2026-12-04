# Section 5: Validation Standards

For platform-specific checks on these examples, see [web, iOS and Android pattern tests](Platform_Testing.md).

## Purpose

Validation is one of the most critical aspects of an audio-first retail experience.

Validation is not simply an error detection mechanism.

Validation is a customer assistance mechanism.

Effective validation helps customers:

- Complete tasks successfully
- Recover from mistakes
- Build confidence
- Continue purchases
- Avoid abandonment
Poor validation causes:

- Frustration
- Confusion
- Loss of confidence
- Increased support requests
- Basket abandonment
- Failed transactions
- This section defines validation requirements for all retail experiences.


## Related Design Guide Phases

This section directly supports:

- [Phase 14: Define Validation Experiences](Designing%20Audio-First%20Retail%20Experiences.md#phase-14-define-validation-experiences)
- [Phase 15: Define Authentication Journeys](Designing%20Audio-First%20Retail%20Experiences.md#phase-15-define-authentication-journeys)
- [Phase 13: Define Basket Behaviour](Designing%20Audio-First%20Retail%20Experiences.md#phase-13-define-basket-behaviour)
- [Phase 18: Define Checkout Experiences](Designing%20Audio-First%20Retail%20Experiences.md#phase-18-define-checkout-experiences)
- [Phase 19: Define Error Handling](Designing%20Audio-First%20Retail%20Experiences.md#phase-19-define-error-handling)
- [Phase 20: Define Retry Journeys](Designing%20Audio-First%20Retail%20Experiences.md#phase-20-define-retry-journeys)

## Related Customer Journeys

Validation applies to:

- Sign In
- Registration
- Password Reset
- Product Search
- Promotion Codes
- Delivery Address Entry
- Payment Entry
- Basket Updates
- Checkout
- Account Management

## Requirement

Validation MUST:

- Identify problems clearly.
- Explain why a problem exists.
- Explain how to fix the problem.
- Support recovery.
- Be available to assistive technologies.
- Be discoverable without visual inspection.
Validation MUST NOT rely solely upon:

- Colour
- Icons
- Position
- Animation
- to communicate errors.


## Rationale

Customers make mistakes.

Retail systems should assume:

- Typing errors
- Memory errors
- Formatting errors
- Incomplete information
- Interrupted journeys
- Validation should support recovery rather than punish mistakes.

The objective is completion.

Not error detection.


## Customer Goal

The customer should always understand:

- What is wrong
- Where the problem exists
- Why it is a problem
- How it can be fixed
- Whether the issue has been resolved
- without searching through a page.


## Poor Implementation

```html
<input
    class="error"
>
```
Problems:

- Error communicated through styling only
- No explanation
- Not available to assistive technologies

## Poor Implementation

```html
<p>
    Error
</p>
```
Problems:

- No context
- No recovery guidance
- No field association

## Preferred Implementation

```html
<label for="postcode">
    Postcode
</label>
```

```html
<input
    id="postcode"
    type="text"
    aria-invalid="true"
    aria-describedby="postcode-error"
>
```

```html
<p
    id="postcode-error"
>
    Enter a valid postcode,
    for example M1 1AA.

</p>
```
Benefits:

- Problem identified
- Recovery guidance provided
- Relationship exposed programmatically

## Reference Implementation

Inline Validation
```html
<label for="email">
    Email Address
</label>
```

```html
<input
    id="email"
    type="email"
    aria-describedby="email-error"
>
```

```html
<p id="email-error">
</p>
```
JavaScript

```js
email.setAttribute('aria-invalid', 'true');
```
```js
emailError.textContent =
    'Enter a valid email address.';
```

On correction, clear the visible error and remove aria-invalid when the field is valid.
Validation Summary
Validation summaries help customers understand all errors before reviewing individual fields. Include links to the affected controls, update inline messages first and focus the summary after a failed submission where appropriate. The summary and its linked fields need to be visible and rendered before moving focus. Avoid a second assertive announcement of the same content.

```html
<div
    id="error-summary"
    tabindex="-1"
>

    <h2>
        There is a problem
    </h2>

    <ul>

        <li>
            <a href="#email">Enter a valid email address</a>
        </li>

        <li>
            <a href="#postcode">Enter a valid postcode</a>
        </li>

    </ul>


</div>
```
Payment Validation
```html
<label for="card-number">
    Card Number
</label>
```

```html
<input
    id="card-number"
    aria-describedby="
        card-number-error
    "
>
```

```html
<p id="card-number-error">
</p>
```
JavaScript

```js
cardNumberError.textContent =
    'Enter a valid card number.';
```
### Promotion code validation

Use the same field, visible error and invalid state in the form’s initial render and server response. This example shows a confirmed expired code. Keep the previous totals accurate and leave the customer a clear way to correct or remove the code.

```html
<label for="promotion">Promotion code</label>
<input id="promotion" name="promotion" type="text" aria-invalid="true" aria-describedby="promotion-error">
<p id="promotion-error">This promotion code has expired. Enter another code or continue without a discount.</p>
```

On a subsequent valid response, clear the invalid state and error. When submission also produces a focused summary, link the summary to the promotion field. Retain other valid values.


## Dynamic Behaviour Example


### Customer Action

Submit checkout form.


### System Behaviour

Postcode validation fails.

HTML
```html
<p
    id="postcode-error"
>

</p>
```
JavaScript
```js
postcodeError.textContent =
    'Enter a valid postcode, for example M1 1AA.';
```

### Expected Outcome

Customer understands:

- Which field is invalid
- Why validation failed
- How to recover

### Expected Announcement

Enter a valid postcode, for example M1 1AA.


## Live Region Example

Validation failures often require immediate awareness.

HTML
```html
<div
    id="validation-status"
    role="alert"
>

</div>
```
JavaScript
```js
validationStatus.textContent =
    'Enter a valid postcode, for example M1 1AA.';
```

### Expected Announcement

Enter a valid postcode, for example M1 1AA.

Sign-In Validation Example
Customer enters incorrect credentials.

HTML

```html
<div
    id="signin-error"
    role="alert"
>

</div>
```
JavaScript

```js
signinError.textContent =
    'Email address or password is incorrect.';
```
Expected announcement:

Email address or password is incorrect.

### Payment field errors and unresolved attempts

Identify a known field error next to its field and, when used, in the linked error summary. For example, ask the customer to correct an expiry date only if the service identifies that issue. Preserve unrelated valid details.

A provider timeout or lost response is a payment state, not a field error. Follow [Payment Standards](Section%2019%3A%20Payment%20Standards.md) and [Retry Standards](Section%2023%3A%20Retry%20Standards.md). Offer status checking or support for the original attempt while its outcome is unresolved, with no fresh payment action.

Recovery Example
Validation should support correction.

Not merely identify problems.

Poor:

Invalid Input
Better:

Enter a valid postcode.
Best:

- Enter a valid postcode,
- for example M1 1AA.
- The best example explains how to succeed.


## Screen Reader Experience


### Entry

Customer enters field.

Expected announcement:

Postcode. Edit text.


### Navigation

Customer moves to another field.

Expected announcement:

Email Address. Edit text.


### Interaction

Customer submits invalid form.

Expected announcement:

There is a problem.


### Success

Expected announcement:

Delivery details saved.


### Error

Expected announcement:

Enter a valid postcode.


### Recovery

Expected announcement:

Enter a valid postcode, for example M1 1AA.


## Comparable experience across interaction modes

Visual presentation may provide:

- Error styling
- Visual grouping
- Error placement
- Visual confirmation
Screen reader customers should receive equivalent information through:

- Announcements
- Error summaries
- Field associations
- Validation messages
- The communication method differs.

The customer outcome should not.

Validation Timing Standards
Validation MAY occur:

On Submission
Preferred for:

- Checkout
- Payment
- Registration
- On Field Exit
Useful for:

- Email validation
- Postcode validation
- During Entry
- Use carefully.

Avoid overwhelming customers with constant validation feedback.

Validation Message Standards
Validation messages SHOULD:

- Use plain language
- Explain problems
- Explain recovery
Preferred:

Enter a valid card number.
Avoid:

Error 3242
Avoid:

Validation Failed

## Acceptance Criteria

Pass if:

- Validation identifies errors clearly.
- Validation supports recovery.
- Validation available to screen readers.
- Error summary provided.
- Errors linked to controls.
- Validation messages understandable.
- Customer can recover independently.
Fail if:

- Validation relies on colour only.
- Errors not announced.
- Recovery guidance absent.
- Validation messages ambiguous.

## Common Anti-Patterns

Colour-Only Validation
```html
<input class="invalid">
```
with no explanation.

Generic Error Messages

### Error

Technical Error Messages
Validation Error 500
Missing Recovery Guidance
Invalid Postcode
without explaining what is valid.

Automatic Error Focus Changes
Moving focus repeatedly while customers are typing.


## Testing Procedure


### Keyboard Test

Verify:

- Validation discoverable.
- Recovery possible.
- Focus predictable.

### Screen Reader Test

Verify:

- Validation announced.
- Error summary announced.
- Error associated with field.
- Recovery instructions available.

### Mobile Screen Reader Test

Verify:

- Validation announced.
- Error messages reachable.
- Recovery manageable.

### Retail Scenario Test

Enter invalid email.
Enter invalid postcode.
Enter invalid payment information.
Submit checkout.
Recover successfully.
Pass if:

- Errors understood.
- Recovery supported.
- Customer remains oriented.

## WCAG 2.2 Mapping

Supports:

- 3.3.1 Error Identification
- 3.3.2 Labels or Instructions
- 3.3.3 Error Suggestion
- 3.3.4 Error Prevention
- 3.3.7 Redundant Entry
- 3.3.8 Accessible Authentication
- 4.1.2 Name, Role, Value

## BBC Screen Reader UX Mapping

Supports:

- Announced Content
- Dynamic Updates
- Recovery Design
- Error Management
- State Changes
- UX Improvements

## Relationship to Later Sections

This section establishes the validation model used throughout:

- Section 6: Authentication Standards
- Section 7: Focus Management Standards
- Section 8: Announcement and Live Region Standards
- Section 15: Basket Standards
- Section 18: Checkout Flow Standards
- Section 19: Payment Standards
- All subsequent validation patterns MUST comply with the requirements defined in this section.
