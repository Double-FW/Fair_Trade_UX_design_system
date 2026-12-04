# Section 24: Session Management Standards

For platform-specific checks on these examples, see [web, iOS and Android pattern tests](Platform_Testing.md).

## Purpose

Session management governs how customer progress, authentication and transaction state are maintained throughout a retail experience.

Customers often spend significant time:

- Searching products
- Comparing options
- Building baskets
- Selecting delivery slots
- Completing checkout
- Entering payment details
Unexpected session loss can result in:

- Lost progress
- Abandoned baskets
- Failed purchases
- Customer frustration
- Reduced trust
The objective is:

Customers should understand session state, receive sufficient warning before session expiry and recover from interruptions with minimal loss of progress.

Session management should preserve confidence and continuity.


## Related Design Guide Phases

This section directly supports:

- [Phase 15: Define Authentication Journeys](Designing%20Audio-First%20Retail%20Experiences.md#phase-15-define-authentication-journeys)
- [Phase 13: Define Basket Behaviour](Designing%20Audio-First%20Retail%20Experiences.md#phase-13-define-basket-behaviour)
- [Phase 18: Define Checkout Experiences](Designing%20Audio-First%20Retail%20Experiences.md#phase-18-define-checkout-experiences)
- [Phase 19: Define Error Handling](Designing%20Audio-First%20Retail%20Experiences.md#phase-19-define-error-handling)
- [Phase 20: Define Retry Journeys](Designing%20Audio-First%20Retail%20Experiences.md#phase-20-define-retry-journeys)
- [Phase 21: Define Dynamic Announcements](Designing%20Audio-First%20Retail%20Experiences.md#phase-21-define-dynamic-announcements)

## Related Customer Journeys

This section applies to:

- Sign In
- Basket Management
- Product Discovery
- Checkout
- Payment
- Order Confirmation
- Account Management
- Order Tracking

## Requirement

Session management MUST communicate:

- Session status
- Session expiry warnings
- Session extensions
- Session expiry outcomes
- Progress preservation status
- Recovery options
Customers MUST understand:

- Whether they are signed in
- Whether progress is being preserved
- Whether the session is expiring
- What happens if it expires
- How to recover
- before session-related disruption occurs.


## Rationale

Unexpected session expiry is one of the most frustrating retail failures.

Customers frequently lose:

- Basket contents
- Delivery selections
- Checkout progress
- Authentication state
- The customer should never be surprised by session expiry.


## Customer Goal

The customer should always understand:

- Current session status
- Remaining session time
- Available recovery options
- Whether information is being preserved
- without needing to infer system behaviour.


## Poor Implementation

Session expires silently.

Customer submits checkout.

Returned to sign-in page.

No explanation provided.

Problems:

- Context lost
- Progress lost
- Confidence damaged

## Preferred Implementation

Customer receives advance warning.

Session can be extended.

Progress is preserved where possible.

Expected outcome:

- Customer remains informed
- Recovery is possible
- Progress protected

## Reference Implementation

### Warning, extension and recovery

Agree the applicable timing behaviour for the service and record any supported exception against [WCAG Timing Adjustable](https://www.w3.org/WAI/WCAG22/Understanding/timing-adjustable.html). Give usable advance warning and a simple extension action where applicable. Use one meaningful alert for an imminent expiry, and avoid repeated countdown announcements.

This host-integrated structure distinguishes warning and completion. Render the warning at the relevant threshold, set the visible time from the server’s expiry, and populate the persistent status with a confirmed outcome.

```html
<p id="session-warning" role="alert"></p>
<form action="/session/extend" method="post">
  <button type="submit" aria-describedby="session-warning">Extend session</button>
</form>
<p id="session-status" role="status"></p>
```

The host implements the protected extension route and reports success, refusal or expiry. After success, show the updated deadline and keep the customer at the current step. After failure or expiry, explain the state and link to the appropriate resume or sign-in path, including which safe details remain. For an unresolved payment, reconnect to its existing status rather than inviting another payment.

Test warning discovery, keyboard extension, confirmation, expiry while busy, and recovery after re-authentication. Confirm the actual deadline and restored values in a test session.

Session Expiry Standards
Customers should understand exactly what happened.

Example
```js
sessionAlert.textContent =
    'Your session has expired.';
```

### Expected Announcement

Your session has expired.


### Recovery

```js
sessionAlert.textContent =
    'Sign in again to continue.';
```

### Expected Announcement

Sign in again to continue.

Basket Persistence Standards
Customers should understand whether basket contents are preserved.

Example
```html
<p>
    Your basket has been saved.
</p>
```
Expected announcement:

Your basket has been saved.

Recovery After Sign-In
```html
<p>
    Basket restored successfully.
</p>
```
Expected announcement:

Basket restored successfully.

Checkout Progress Preservation Standards

Distinguish the guest session, signed-in session and payment attempt. Tell customers which details were restored, what expired and where they can resume. On sign-in, make any guest and account basket merge clear and reviewable. Recheck stock, price, discounts and slots rather than presenting restored values as current. Retain only what is needed for the supported recovery flow. Reconnect to the existing payment attempt before enabling a new purchase action if its outcome is unresolved.

Checkout progress should be preserved whenever practical.

Example
```html
<p>
    Your checkout progress has been saved.
</p>
```
Expected announcement:

Your checkout progress has been saved.

Return Example
```html
<p>
    Continue checkout where you left off.
</p>
```
Expected announcement:

Continue checkout where you left off.

Authentication Renewal Standards
Authentication may need renewal during long sessions.

Example
```html
<p>
    Please verify your identity to continue.
</p>
```
Expected announcement:

Please verify your identity to continue.

Customers should understand:

- Why re-authentication is required
- What information remains preserved
- Payment Session Standards
When a payment session expires, look up the existing attempt before restarting payment. Choose recovery based on the recorded outcome. The example below applies only if payment details need to be re-entered and a new attempt is confirmed safe.

Example
```js
paymentStatus.textContent =
    'Payment session expired.';
```
Expected announcement:

Payment session expired.


### Recovery

```js
paymentStatus.textContent =
    'Review payment details before continuing.';
```
Expected announcement:

Review payment details before continuing.

Customers should never be encouraged to resubmit payment when payment status is unknown.

Delivery Slot Preservation Standards
Delivery slots may expire during long checkout journeys.

Example
```js
deliveryStatus.textContent =
    'Selected delivery slot has expired.';
```
Expected announcement:

Selected delivery slot has expired.


### Recovery

```js
deliveryStatus.textContent =
    'Choose another delivery slot.';
```
Expected announcement:

Choose another delivery slot.

Session Timeout Warning Standards
Customers SHOULD receive adequate warning.

Recommended timing:

Warning 10 minutes before expiry

Reminder 5 minutes before expiry

Final warning 2 minutes before expiry
The exact timing may vary according to risk and business requirements.

Mobile Session Management Standards
Mobile customers frequently experience interruptions.

Examples:

- Incoming calls
- App switching
- Connectivity changes
- Device locking
- Session preservation becomes particularly important.

Customers should not lose progress unnecessarily.

Recovery Example
```html
<button>
    Restore Previous Session
</button>
```
Expected announcement:

Restore Previous Session. Button.

Concurrent Session Standards
If another sign-in affects the session:

Customers should be informed.

Example
```js
sessionAlert.textContent =
    'Your account was signed in on another device.';
```
Expected announcement:

Your account was signed in on another device.


## Screen Reader Experience


### Entry

Expected announcement:

Account Overview. Heading level 1.


### Navigation

Customer continues shopping.


### Interaction

Session warning appears.

Expected announcement:

Your session will expire in 5 minutes.


### Success

Expected announcement:

Session extended.


### Error

Expected announcement:

Your session has expired.


### Recovery

Expected announcement:

Sign in again to continue.


## Comparable experience across interaction modes

Visual presentation may communicate:

- Timeout banners
- Modal warnings
- Authentication prompts
- Basket preservation messages
Screen reader customers should receive equivalent understanding through:

- Live region announcements
- Status messaging
- Recovery guidance
- Persistent structure
- The communication method differs.

The customer outcome should not.

Session Management Structure Standards
Recommended sequence:

Session Active

↓

Expiry Warning

↓

Extension Opportunity

↓

Expiry

↓


### Recovery


↓

Restoration
This sequence supports customer confidence.


## Acceptance Criteria

Pass if:

- Session warnings communicated.
- Session expiry communicated.
- Recovery available.
- Progress preserved where practical.
- Basket restoration supported.
- Checkout restoration supported.
- Payment state handled safely.
Fail if:

- Session expires silently.
- Progress lost unnecessarily.
- Recovery unavailable.
- Customers unsure what happened.

## Common Anti-Patterns

Silent Session Timeout
Basket Loss Without Warning
Checkout Progress Loss
Requiring Full Restart
When progress could reasonably be restored.

Unexplained Re-Authentication
Unsafe Payment Retries
Retrying payment when payment status is unknown.


## Testing Procedure


### Keyboard Test

Verify:

- Warning controls reachable.
- Session extension possible.
- Recovery controls reachable.

### Screen Reader Test

Verify:

- Warnings announced.
- Expiry announced.
- Recovery announced.
- Restoration announced.

### Mobile Screen Reader Test

Verify:

- Session interruptions communicated.
- Restoration understandable.
- Progress preserved where possible.

### Retail Scenario Test

Sign in.
Build basket.
Begin checkout.
Trigger session warning.
Extend session.
Trigger forced expiry.
Restore progress.
Continue checkout.
Pass if:

- Customer remains informed.
- Progress preserved whenever possible.
- Recovery achievable.

## WCAG 2.2 Mapping

Supports:

- 2.2.1 Timing Adjustable
- 2.2.6 Timeouts
- 3.2.2 On Input
- 3.3.4 Error Prevention
- 4.1.2 Name, Role, Value
- 4.1.3 Status Messages

## BBC Screen Reader UX Mapping

Supports:

- Session Management
- Recovery Design
- Dynamic Updates
- Customer Confidence
- Announced Content
- UX Improvements

## Relationship to Later Sections

This section establishes the session management model used throughout:

- Section 25: WCAG 2.2 Mapping
- Section 26: Screen Reader Test Scripts
- Section 27: Accessibility Acceptance Criteria
- Section 28: Research and Optimisation Requirements
- Section 29: Dark Patterns and Inclusive Experience Review
- All session management implementations MUST comply with the requirements defined in this section.
