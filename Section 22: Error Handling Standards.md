# Section 22: Error Handling Standards

For platform-specific checks on these examples, see [web, iOS and Android pattern tests](Platform_Testing.md).

## Purpose

Errors are inevitable within retail experiences.

Customers may encounter errors during:

- Search
- Product discovery
- Authentication
- Basket updates
- Delivery selection
- Checkout
- Payment
- Order tracking
The quality of error handling often determines whether a customer:

- Successfully completes a task
- Abandons the task
- Contacts support
- Trusts the service
- Error handling should not simply communicate failure.

It should support recovery.

The objective is:

Customers should always understand what happened, why it happened, what they can do next and how to recover successfully.


## Related Design Guide Phases

This section directly supports:

- [Phase 14: Define Validation Experiences](Designing%20Audio-First%20Retail%20Experiences.md#phase-14-define-validation-experiences)
- [Phase 19: Define Error Handling](Designing%20Audio-First%20Retail%20Experiences.md#phase-19-define-error-handling)
- [Phase 20: Define Retry Journeys](Designing%20Audio-First%20Retail%20Experiences.md#phase-20-define-retry-journeys)
- [Phase 21: Define Dynamic Announcements](Designing%20Audio-First%20Retail%20Experiences.md#phase-21-define-dynamic-announcements)
- [Phase 24: Research and Optimisation Framework](Designing%20Audio-First%20Retail%20Experiences.md#phase-24-research-and-optimisation-framework)

## Related Customer Journeys

This section applies to:

- Search
- Filtering
- Authentication
- Product Selection
- Basket Management
- Delivery Selection
- Checkout
- Payment
- Order Confirmation
- Order Tracking

## Requirement

Every error experience MUST communicate:

- What happened
- Why it happened
- Whether customer action is required
- How recovery can occur
- What happens next
Customers MUST understand:

- The impact of the error
- Available recovery options
- Whether progress has been lost
- Errors MUST support recovery whenever recovery is possible.


## Rationale

Many retail experiences communicate failures poorly.

Examples include:

- Generic messages
- Technical messages
- Dead ends
- Unexplained failures
Poor error handling causes:

- Customer frustration
- Additional support contacts
- Abandoned purchases
- Reduced trust
- The customer should never be left guessing.


## Customer Goal

The customer should always understand:

- What failed
- Why it failed
- How to fix it
- Whether retrying is appropriate
- What alternatives exist
- without needing specialist knowledge.


## Poor Implementation

```html
<p>
    Error
</p>
```
Problems:

- Cause unknown
- Impact unknown
- Recovery unavailable

## Poor Implementation

```html
<p>
    Error Code 500
</p>
```
Problems:

- Technical language
- Customer action unclear
- Recovery absent

## Preferred Implementation

```html
<p>
    Payment unsuccessful.
    Please check your payment details
    and try again.
</p>
```
Benefits:

- Problem identified
- Recovery identified
- Customer can continue

## Reference Implementation

Standard Error Structure
```html
<section>

    <h2>
        There Is A Problem
    </h2>

    <p>
        Enter a valid postcode,
        for example M1 1AA.
    </p>

</section>
```
Expected announcement:

There Is A Problem.

Enter a valid postcode, for example M1 1AA.

Error Summary
Forms with multiple errors SHOULD provide an error summary. This fragment assumes the corresponding form controls have the IDs `postcode` and `email`. Place the visible summary before the form, focus it after submission where appropriate, and link each message to its field. Follow [Validation Standards](Section%205%3A%20Validation%20Standards.md) for field-level messages and recovery.

```html
<div
    id="error-summary"
    tabindex="-1"
>

    <h2>
        There Is A Problem
    </h2>

    <ul>

        <li>
            <a href="#postcode">Enter a valid postcode</a>
        </li>

        <li>
            <a href="#email">Enter a valid email address</a>
        </li>

    </ul>


</div>
```

## Dynamic Behaviour Example


### Customer Action

Submit payment.


### System Behaviour

The payment provider confirms a decline and the service determines a new attempt is safe.

HTML
```html
<div
    id="payment-error"
    role="alert"
>

</div>
```
JavaScript
```js
paymentError.textContent =
    'Payment unsuccessful. Please try again.';
```

### Expected Outcome

Customer understands:

- Payment failed
- Retry is possible
- Purchase not completed

### Expected Announcement

Payment unsuccessful. Please try again.


## Live Region Example

Critical errors must be announced immediately.

HTML
```html
<div
    role="alert"
    id="error-status"
>

</div>
```
JavaScript
```js
errorStatus.textContent =
    'Selected delivery slot is unavailable.';
```

### Expected Announcement

Selected delivery slot is unavailable.

Error Classification Standards
Not all errors are equally severe.

Input Errors
Customer entered invalid information.

Examples:

- Invalid postcode
- Invalid email address
- Missing field
Preferred response:

Explain the issue.

Explain how to fix it.
Business Rule Errors
Customer request violates business constraints.

Examples:

- Product out of stock
- Delivery unavailable
- Promotion expired
Preferred response:

Explain the issue.

Provide an alternative.
System Errors
Technical failures outside customer control.

Examples:

- Search unavailable
- Payment service unavailable
- Basket update failure
Preferred response:

Acknowledge failure.

Provide recovery guidance.
Security Errors
Authentication and session failures.

Examples:

- Incorrect password
- Verification code expired
- Session timeout
Preferred response:

Explain the issue.

Support recovery.
Search Error Standards
Poor:

Search Failed
Preferred:

Search unavailable.

Please try again.
Best:

Search unavailable.

Please try again later or browse categories.
Basket Error Standards
Example:

```js
basketError.textContent =
    'Item could not be added to basket.';
```
Expected announcement:

Item could not be added to basket.

Recovery:

```js
basketError.textContent =
    'Please try again.';
```
Expected announcement:

Please try again.

Authentication Error Standards
Poor:

Login Failed
Preferred:

Email address or password is incorrect.
Recovery:

- Reset Password
- Link provided.

### Payment errors

Use the confirmed state from [Payment Standards](Section%2019%3A%20Payment%20Standards.md). Give a recovery action when safe. When status is pending or unknown, explain that the service is checking the original attempt, provide a status or support route and keep its reference available. Offer no new attempt while the original outcome is unresolved. Only say that no money has been taken when the provider confirms that fact.

Delivery Error Standards
Example:

Selected delivery slot is no longer available.
Recovery:

- Choose another delivery slot.
- Product Availability Errors
Example:

Product is no longer available.
Recovery:

- View similar products.
- Session Error Standards
Example:

Your session has expired.
Recovery:

- Sign in again to continue.
- Error Prevention Standards
- Whenever possible, prevent rather than report.

Examples:

- Inline validation
- Availability checks
- Delivery eligibility checks
- Payment verification
- The best error is the one customers never encounter.

Recovery Path Standards
Every recoverable error SHOULD provide:

- Retry
- Alternative action
- Support route
Preferred:

```html
<button>
    Try Again
</button>
```
```html
<a href="/support">
    Contact Support
</a>
```

## Screen Reader Experience


### Entry

Expected announcement:

There Is A Problem.


### Navigation

Customer reviews error details.


### Interaction

Customer chooses recovery option.


### Success

Expected announcement:

Details updated successfully.


### Error

Expected announcement:

Selected delivery slot is unavailable.


### Recovery

Expected announcement:

Choose another delivery slot.


## Comparable experience across interaction modes

Visual presentation may provide:

- Error banners
- Highlighted fields
- Inline messages
- Warning icons
Screen reader customers should receive equivalent understanding through:

- Alerts
- Error summaries
- Recovery instructions
- Structured navigation
- The communication method differs.

The customer outcome should not.

Error Message Writing Standards
Every error message SHOULD:

- Use plain language
- Explain the problem
- Explain the recovery path
Preferred:

Enter a valid postcode, for example M1 1AA.
Avoid:

- Postcode validation failed.
- Error Structure Standards
Recommended sequence:

Problem

↓

Impact

↓


### Recovery


↓

Alternative

↓

Support
This structure supports confidence.


## Acceptance Criteria

Pass if:

- Errors understandable.
- Errors announced.
- Recovery available.
- Technical language avoided.
- Recovery paths accessible.
- Customers remain oriented.
Fail if:

- Errors ambiguous.
- Errors technical.
- Recovery unavailable.
- Customers forced into dead ends.

## Common Anti-Patterns

Generic Error Messages

### Error

Technical Error Messages
Server Validation Failure
Dead-End Errors
No recovery path provided.

Silent Failures
Action fails without feedback.

Missing Support Route
No assistance available.

Customer-Blaming Language
You entered invalid information.
Prefer neutral language.


## Testing Procedure


### Keyboard Test

Verify:

- Error summaries reachable.
- Recovery controls reachable.

### Screen Reader Test

Verify:

- Errors announced.
- Recovery instructions announced.
- Error summaries discoverable.

### Mobile Screen Reader Test

Verify:

- Recovery understandable.
- Errors remain easy to locate.

### Retail Scenario Test

Trigger validation error.
Trigger search failure.
Trigger basket update failure.
Trigger delivery slot failure.
Trigger payment failure.
Recover from each.
Pass if:

- Customer understands every error.
- Recovery available.
- Progress preserved where possible.

## WCAG 2.2 Mapping

Supports:

- 3.3.1 Error Identification
- 3.3.2 Labels or Instructions
- 3.3.3 Error Suggestion
- 3.3.4 Error Prevention
- 4.1.2 Name, Role, Value
- 4.1.3 Status Messages

## BBC Screen Reader UX Mapping

Supports:

- Error Handling
- Recovery Design
- Dynamic Updates
- Announced Content
- Customer Confidence
- UX Improvements

## Relationship to Later Sections

This section establishes the error model used throughout:

- Section 23: Retry Standards
- Section 24: Session Management Standards
- Section 25: WCAG Mapping
- Section 26: Screen Reader Test Scripts
- All error experiences MUST comply with the requirements defined in this section.
