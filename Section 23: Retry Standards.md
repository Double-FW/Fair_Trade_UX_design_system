# Section 23: Retry Standards

For platform-specific checks on these examples, see [web, iOS and Android pattern tests](Platform_Testing.md).

## Purpose

Retry mechanisms allow customers to recover from temporary failures without restarting an entire journey.

Retry experiences occur throughout retail services including:

- Search
- Product discovery
- Authentication
- Basket updates
- Delivery selection
- Checkout
- Payment
- Order confirmation
- Order tracking
- A retry experience should reduce effort.

It should not create uncertainty.

The objective is:

Customers should always know whether retrying is possible, whether retrying is safe and what outcome to expect.

Retry should increase confidence rather than introduce risk.


## Related Design Guide Phases

This section directly supports:

- [Phase 19: Define Error Handling](Designing%20Audio-First%20Retail%20Experiences.md#phase-19-define-error-handling)
- [Phase 20: Define Retry Journeys](Designing%20Audio-First%20Retail%20Experiences.md#phase-20-define-retry-journeys)
- [Phase 21: Define Dynamic Announcements](Designing%20Audio-First%20Retail%20Experiences.md#phase-21-define-dynamic-announcements)
- [Phase 24: Research and Optimisation Framework](Designing%20Audio-First%20Retail%20Experiences.md#phase-24-research-and-optimisation-framework)

## Related Customer Journeys

This section applies to:

- Search
- Authentication
- Basket Management
- Delivery Selection
- Checkout
- Payment
- Order Confirmation
- Order Tracking

## Requirement

Retry experiences MUST communicate:

- Why retry is available
- Whether retry is safe
- What will happen when retry occurs
- Whether previous progress is preserved
- Whether customer action is required
Customers MUST understand:

- When retry is appropriate
- When retry is unnecessary
- When retry could cause duplication
- What alternatives exist
- Retry controls MUST NOT create ambiguity.


## Rationale

Customers often encounter temporary failures.

Examples include:

- Network interruptions
- Service availability issues
- Expired delivery slots
- Authentication failures
- Payment provider timeouts
Without appropriate retry support customers may:

- Abandon purchases
- Repeat actions unnecessarily
- Create duplicate requests
- Contact support unnecessarily
- Retry experiences should support confidence and recovery.


## Customer Goal

The customer should always understand:

- What failed
- Whether retrying is appropriate
- What the retry will do
- Whether information has been preserved
- without needing technical knowledge.


## Poor Implementation

```html
<button>
    Retry
</button>
```
Problems:

- Outcome unclear
- Scope unclear
- Customer uncertainty increased

## Preferred Implementation

```html
<button>
    Retry Search
</button>
```
Benefits:

- Action explicit
- Outcome explicit
- Reduced ambiguity

## Reference Implementation

Retry Button
```html
<button>
    Try Again
</button>
```
Suitable when the failed action is obvious.

Contextual Retry
```html
<button>
    Retry Payment
</button>
```
Use this example only when the earlier payment attempt is confirmed safe to retry.

Expected announcement:

Retry Payment. Button.

Retry Status Region
```html
<div
    id="retry-status"
    role="status"
>

</div>
```
Used to communicate retry progress and outcomes.


## Dynamic Behaviour Example


### Customer Action

Customer activates:

Retry Search


### System Behaviour

Search executes again.

HTML
```html
<div
    id="retry-status"
    role="status"
>

</div>
```
JavaScript
```js
retryStatus.textContent =
    'Retrying search.';
```

### Expected Outcome

Customer understands:

- Retry started
- Search in progress
- Outcome pending

### Expected Announcement

Retrying search.


## Live Region Example

Retry outcomes should always be communicated.

HTML
```html
<div
    id="retry-status"
    role="status"
>

</div>
```
JavaScript
```js
retryStatus.textContent =
    '84 products found.';
```

### Expected Announcement

84 products found.

Search Retry Standards
Customer encounters search failure.


### Error

Search unavailable.

### Recovery

```html
<button>
    Retry Search
</button>
```

### Success

84 products found.
Retry should preserve search criteria wherever possible.

Filter Retry Standards
If filter updates fail:

Filters could not be updated.
Recovery:

```html
<button>
    Retry Filter Update
</button>
```
Expected announcement:

Retrying filter update.

Basket Retry Standards
Basket operations should preserve customer intent.

Example
Item could not be added to basket.
Recovery:

```html
<button>
    Try Adding Item Again
</button>
```
Expected announcement:

Retrying basket update.

Authentication Retry Standards
Authentication failures require particular care.

Failed Password Example
Retrying immediately may be appropriate.

Email address or password is incorrect.
Recovery:

- Try again.
- or

Reset Password.
Verification Code Example
Verification code expired.
Recovery:

```html
<button>
    Send New Verification Code
</button>
```
Expected announcement:

New verification code sent.

Delivery Retry Standards
Delivery availability may change dynamically.

Example
Selected delivery slot unavailable.
Recovery:

```html
<button>
    Reload Delivery Slots
</button>
```
Expected announcement:

Reloading delivery slots.


### Success

12 delivery slots available.
### Payment retry and uncertainty

Show Retry Payment or another payment action only after the previous attempt is confirmed safe to retry. Explain the previous outcome and the consequence of the new action. Preserve valid order details and review any changed amount before resubmitting.

While the original outcome is pending or unknown, offer Check Payment Status and an accessible support route with the attempt or order reference. A status check must not create a new payment. Use the outcomes in [Payment Standards](Section%2019%3A%20Payment%20Standards.md).

Automatic Retry Standards

A payment status request can retrieve the state of the existing attempt. It cannot start, resubmit or silently repeat a purchase. Keep the customer-visible outcome and safe status or support actions consistent with [the payment outcome table](Section%2019%3A%20Payment%20Standards.md).

Automatic retry MAY be appropriate for:

- Non-destructive requests
- Background requests
- Search
- Content retrieval
- Example
```js
status.textContent =
    'Connection lost. Retrying automatically.';
```
Expected announcement:

Connection lost. Retrying automatically.

Manual Retry Standards
Manual retry SHOULD be preferred for:

- Payment
- Authentication
- Account Changes
- Basket Changes
- Customers should remain in control.

Retry Limit Standards
Where limits exist they should be communicated clearly.

Example
You have 1 attempt remaining.
Expected announcement:

You have 1 attempt remaining.

Account Lockout Example
Too many unsuccessful attempts.
Recovery:

- Reset your password.
- Progress Preservation Standards
- Retry should preserve information whenever possible.

Example
Customer enters:

- Delivery Address
- Error occurs.

Retry should not require re-entering unchanged information.

Customer Communication
Your details have been preserved.
Expected announcement:

Your details have been preserved.

Session Expiry Retry Standards
Session expiry requires clear recovery.

Example
Your session has expired.
Recovery:

```html
<button>
    Sign In Again
</button>
```
Expected announcement:

Sign In Again.

Retry Failure Standards
Repeated failures should provide alternatives.

Example
Retry unsuccessful.
Recovery:

```html
<a href="/support">
    Contact Customer Support
</a>
```
Expected announcement:

Contact Customer Support.


## Screen Reader Experience


### Entry

Expected announcement:

There Is A Problem.


### Navigation

Customer reviews error.


### Interaction

Customer activates retry.

Expected announcement:

Retrying search.


### Success

Expected announcement:

84 products found.


### Error

Expected announcement:

Retry unsuccessful.


### Recovery

Expected announcement:

Contact Customer Support.


## Comparable experience across interaction modes

Visual presentation may communicate:

- Retry buttons
- Loading indicators
- Recovery guidance
- Status messaging
Screen reader customers should receive equivalent understanding through:

- Announcements
- Explicit controls
- Progress messaging
- Recovery paths
- The communication method differs.

The customer outcome should not.

Retry Decision Standards
Customers should understand:

Can I retry?

Should I retry?

What happens if I retry?

What happens if I do not retry?
The answers to these questions should always be available.


## Acceptance Criteria

Pass if:

- Retry actions understandable.
- Retry outcomes communicated.
- Progress preserved where possible.
- Payment retries safe.
- Recovery alternatives available.
- Retry failures communicated.
Fail if:

- Retry purpose unclear.
- Retry causes duplication.
- Recovery unavailable.
- Progress unnecessarily lost.

## Common Anti-Patterns

Blind Retry
Retry offered without explanation.

Duplicate Payment Risk
Encouraging payment retry before payment outcome confirmed.

Retry Without Status Updates
Retry Losing Customer Data
Infinite Retry Loops
Recovery Dead Ends
Retry fails with no alternatives provided.


## Testing Procedure


### Keyboard Test

Verify:

- Retry actions reachable.
- Recovery actions reachable.

### Screen Reader Test

Verify:

- Retry availability announced.
- Retry progress announced.
- Retry outcomes announced.

### Mobile Screen Reader Test

Verify:

- Retry understandable.
- Progress understandable.
- Recovery accessible.

### Retail Scenario Test

Trigger search failure.
Retry search.
Trigger basket update failure.
Retry basket update.
Trigger delivery slot failure.
Retry delivery slot retrieval.
Trigger payment failure.
Verify safe recovery path.
Pass if:

- Retry behaviour predictable.
- Customer confidence maintained.
- Recovery achievable.

## WCAG 2.2 Mapping

Supports:

- 3.3.1 Error Identification
- 3.3.3 Error Suggestion
- 3.3.4 Error Prevention
- 4.1.2 Name, Role, Value
- 4.1.3 Status Messages

## BBC Screen Reader UX Mapping

Supports:

- Retry Journeys
- Recovery Design
- Dynamic Updates
- Announced Content
- Customer Confidence
- UX Improvements

## Relationship to Later Sections

This section establishes the retry model used throughout:

- Section 24: Session Management Standards
- Section 25: WCAG 2.2 Mapping
- Section 26: Screen Reader Test Scripts
- Section 27: Accessibility Acceptance Criteria
- All retry experiences MUST comply with the requirements defined in this section.
