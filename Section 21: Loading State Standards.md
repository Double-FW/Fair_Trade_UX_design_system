# Section 21: Loading State Standards

For platform-specific checks on these examples, see [web, iOS and Android pattern tests](Platform_Testing.md).

## Purpose

Loading states communicate that an action has started, is progressing or has completed.

For sighted customers, loading is often communicated using:

- Spinners
- Progress bars
- Skeleton screens
- Animations
- Status banners
Screen reader users frequently receive no information unless loading behaviour is implemented intentionally.

Without appropriate loading communication, customers may believe:

- An action failed
- A control did not respond
- The system is frozen
- Additional activation is required
This frequently leads to:

- Duplicate submissions
- Abandoned journeys
- Payment concerns
- Reduced customer confidence
The objective is:

Customers should always understand when processing has started, whether it is continuing and when it has completed.


## Related Design Guide Phases

This section directly supports:

- [Phase 12: Define Loading Experiences](Designing%20Audio-First%20Retail%20Experiences.md#phase-12-define-loading-experiences)
- [Phase 19: Define Error Handling](Designing%20Audio-First%20Retail%20Experiences.md#phase-19-define-error-handling)
- [Phase 20: Define Retry Journeys](Designing%20Audio-First%20Retail%20Experiences.md#phase-20-define-retry-journeys)
- [Phase 21: Define Dynamic Announcements](Designing%20Audio-First%20Retail%20Experiences.md#phase-21-define-dynamic-announcements)

## Related Customer Journeys

This section applies to:

- Search
- Filtering
- Sorting
- Pagination
- Authentication
- Basket Updates
- Delivery Selection
- Checkout
- Payment
- Order Confirmation

## Requirement

Loading experiences MUST communicate:

- Action initiation
- Processing state
- Completion state
- Failure state
- Recovery options
Customers MUST understand:

- Something is happening
- The action was received
- The process has completed
- Additional action is not required
- Loading indicators MUST NOT rely solely on visual presentation.


## Rationale

Loading states are often invisible to screen reader users.

Customers may repeatedly activate controls because they do not realise processing has already begun.

Loading communication is especially important during:

- Search
- Authentication
- Delivery slot retrieval
- Payment processing
- Order confirmation

## Customer Goal

The customer should always understand:

- When processing starts
- Whether they need to wait
- Whether they can continue
- Whether action is required
- without relying on visual indicators.


## Poor Implementation

```html
<div
    class="spinner"
></div>
```
Problems:

- Visual only
- No announcement
- Customer uncertainty
- Increased duplicate actions

## Preferred Implementation

```html
<div
    id="loading-status"
    role="status"
>

</div>
```
```js
loadingStatus.textContent =
    'Searching products.';
```
Benefits:

- Action acknowledged
- Progress understood
- Confidence maintained

## Reference Implementation

Standard Loading Status
```html
<div
    id="loading-status"
    role="status"
>

</div>
```
Search Loading
```js
loadingStatus.textContent =
    'Searching products.';
```
Expected announcement:

Searching products.

Completion
```js
loadingStatus.textContent =
    '84 products found.';
```
Expected announcement:

84 products found.


## Dynamic Behaviour Example


### Customer Action

Customer activates:

Search


### System Behaviour

Results begin loading.

HTML
```html
<div
    id="search-status"
    role="status"
>

</div>
```
JavaScript
```js
searchStatus.textContent =
    'Searching products.';
```

### Expected Outcome

Customer understands:

- Action succeeded
- Search underway
- Results pending

### Expected Announcement

Searching products.


## Live Region Example

Loading states should be announced without moving focus.

HTML
```html
<div
    id="loading-status"
    role="status"
>

</div>
```
JavaScript
```js
loadingStatus.textContent =
    'Loading additional products.';
```

### Expected Announcement

Loading additional products.

Completion
```js
loadingStatus.textContent =
    '24 additional products loaded.';
```
Expected announcement:

24 additional products loaded.

Search Loading Standards
Customers should understand:

- Search started
- Search completed
- Search failed
- Start
```js
status.textContent =
    'Searching products.';
```

### Success

```js
status.textContent =
    '84 products found.';
```
Failure
```js
status.textContent =
    'Search unavailable.';
```
Filter Loading Standards
Preferred:

```js
status.textContent =
    'Applying filter.';
```
Completion:

```js
status.textContent =
    '18 products found.';
```
Better:

```js
status.textContent =
    'Brand filter applied. 18 products found.';
```
Customer outcomes are more important than internal technical states.

Pagination Loading Standards
Start:

```js
paginationStatus.textContent =
    'Loading additional products.';
```
Completion:

```js
paginationStatus.textContent =
    '24 products loaded.';
```
Expected announcement:

24 products loaded.

Basket Loading Standards
Basket updates should acknowledge customer actions.

Example
```js
basketStatus.textContent =
    'Adding item to basket.';
```
Completion:

```js
basketStatus.textContent =
    'Item added to basket.';
```
Expected announcement:

Item added to basket.

Delivery Loading Standards
Delivery slot loading can take significant time.

Example
```js
deliveryStatus.textContent =
    'Loading delivery slots.';
```
Completion:

```js
deliveryStatus.textContent =
    '12 delivery slots available.';
```
Expected announcement:

12 delivery slots available.

Authentication Loading Standards
Customers should understand that sign-in is occurring.

Example
```js
signinStatus.textContent =
    'Signing in.';
```
Completion:

```js
signinStatus.textContent =
    'Signed in successfully.';
```
Expected announcement:

Signed in successfully.

Payment Loading Standards
Use processing until an authoritative outcome is available. A timeout or lost response may mean status is unknown. Keep the attempt reference and expose status and support, and follow the outcomes in [Payment Standards](Section%2019%3A%20Payment%20Standards.md).

Example
```js
paymentStatus.textContent =
    'Processing payment.';
```
Expected announcement:

Processing payment.

Completion
```js
paymentStatus.textContent =
    'Payment accepted.';
```
Expected announcement:

Payment accepted.

Failure
```js
paymentStatus.textContent =
    'Payment unsuccessful.';
```
Expected announcement:

Payment unsuccessful.

Order Confirmation Loading Standards
Where confirmation details load asynchronously, show a completion message only when the order is recorded as confirmed:

Example
```js
orderStatus.textContent =
    'Preparing order confirmation.';
```
Completion:

```js
orderStatus.textContent =
    'Order confirmed.';
```
Expected announcement:

Order confirmed.

Long-Running Operations
Operations lasting more than a few seconds should provide reassurance.

Example
```js
status.textContent =
    'Still processing. Please wait.';
```
Expected announcement:

Still processing. Please wait.

Extended Example
```js
status.textContent =
    'Your order is still being processed.';
```
This is preferable to repeated silent waiting.

### Progress and unresolved submissions

Use a named progress element when progress can be measured. Use an indeterminate progress indicator or visible status for waiting when no estimate is known. Supply meaningful state changes instead of announcing every increment.

```html
<label for="upload-progress">Uploading return evidence</label>
<progress id="upload-progress" max="100" value="50">50%</progress>
```

For an in-place payment update, keep one visible, persistent status outside any subtree marked busy. Keep a status route and support reachable even when repeat purchase actions are unavailable. Blocking repeat activation in the browser supplements the host’s duplicate protection and does not confirm receipt of the submission. Follow [the payment outcomes](Section%2019%3A%20Payment%20Standards.md) for processing, unknown or pending, confirmed decline and confirmed order.

```html
<p id="purchase-status" role="status">We are checking your payment.</p>
<p><a href="/checkout/payment-status">Check payment status</a></p>
<p><a href="/support/orders">Get help with this order</a></p>
```

The host must bind the status route to the existing attempt and verify access. Checking status does not submit a new payment. Verify slow processing, an interrupted connection and a delayed final result.

Skeleton Screens
Skeleton screens are visual aids only.

They MUST NOT be relied upon as the sole loading indicator.

Provide announcements in addition.


## Screen Reader Experience


### Entry

Expected announcement:

Search Products. Heading level 1.


### Navigation

Customer activates search.


### Interaction

Expected announcement:

Searching products.


### Success

Expected announcement:

84 products found.


### Error

Expected announcement:

Search unavailable.


### Recovery

Expected announcement:

Please try again.


## Comparable experience across interaction modes

Visual presentation may communicate:

- Spinners
- Skeleton screens
- Progress bars
- Status banners
- Completion indicators
Screen reader customers should receive equivalent understanding through:

- Live regions
- Status announcements
- Progress announcements
- Completion announcements
- The communication method differs.

The customer outcome should not.

Loading Structure Standards
Recommended sequence:

Action Initiated

↓

Processing

↓

Progress (Optional)

↓

Complete

or

Failed

↓


### Recovery

This sequence supports customer confidence.


## Acceptance Criteria

Pass if:

- Processing announced.
- Completion announced.
- Failure announced.
- Recovery available.
- Duplicate submissions discouraged.
- Long-running operations acknowledged.
Fail if:

- Loading is visual only.
- Processing silent.
- Completion silent.
- Customers retry unnecessarily.

## Common Anti-Patterns

Spinner Only
Skeleton Screen Only
Silent Processing
Silent Completion
Silent Failure
Duplicate Submission Risk
Customer uncertain whether action was received.


## Testing Procedure


### Keyboard Test

Verify:

- Processing state discoverable.
- Completion state discoverable.

### Screen Reader Test

Verify:

- Loading announced.
- Completion announced.
- Failures announced.
- Progress announced where applicable.

### Mobile Screen Reader Test

Verify:

- Processing states understandable.
- Long-running operations communicated.

### Retail Scenario Test

Search for products.
Apply filters.
Load additional products.
Sign in.
Choose delivery slot.
Submit payment.
Receive order confirmation.
Pass if:

- Every significant loading state is communicated.
- Customers understand system activity.
- Confidence maintained throughout.

## WCAG 2.2 Mapping

Supports:

- 1.3.1 Info and Relationships
- 2.2.1 Timing Adjustable
- 3.2.2 On Input
- 4.1.2 Name, Role, Value
- 4.1.3 Status Messages

## BBC Screen Reader UX Mapping

Supports:

- Loading Experiences
- Dynamic Updates
- Announced Content
- Recovery Design
- Customer Confidence
- UX Improvements

## Relationship to Later Sections

This section establishes the loading behaviour model used throughout:

- Section 22: Error Handling Standards
- Section 23: Retry Standards
- Section 24: Session Management Standards
- All loading experiences MUST comply with the requirements defined in this section.
