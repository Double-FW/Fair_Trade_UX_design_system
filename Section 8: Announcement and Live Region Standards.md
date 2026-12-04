# Section 8: Announcement and Live Region Standards

For platform-specific checks on these examples, see [web, iOS and Android pattern tests](Platform_Testing.md).

## Purpose

Announcements are the primary mechanism by which dynamic changes are communicated to screen reader users.

Sighted customers can often observe:

- Loading indicators
- Result changes
- Basket updates
- Validation errors
- Stock updates
- Delivery changes
- Payment outcomes
- without additional assistance.

Screen reader customers require equivalent information to be communicated programmatically.

This section defines the announcement standards, live region patterns and communication strategies used throughout audio-first retail experiences.

The objective is:

Announce meaningful customer outcomes without overwhelming the customer.

Announcements should improve understanding.

Announcements should not become background noise.


## Related Design Guide Phases

This section directly supports:

- [Phase 12: Define Loading Experiences](Designing%20Audio-First%20Retail%20Experiences.md#phase-12-define-loading-experiences)
- [Phase 19: Define Error Handling](Designing%20Audio-First%20Retail%20Experiences.md#phase-19-define-error-handling)
- [Phase 20: Define Retry Journeys](Designing%20Audio-First%20Retail%20Experiences.md#phase-20-define-retry-journeys)
- [Phase 21: Define Dynamic Announcements](Designing%20Audio-First%20Retail%20Experiences.md#phase-21-define-dynamic-announcements)
- [Phase 24: Research and Optimisation Framework](Designing%20Audio-First%20Retail%20Experiences.md#phase-24-research-and-optimisation-framework)

## Related Customer Journeys

This section applies to:

- Product Search
- Product Discovery
- Product Comparison
- Filtering
- Basket Management
- Authentication
- Checkout
- Payment
- Delivery Selection
- Order Confirmation

## Requirement

Meaningful changes MUST be communicated.

Announcements MUST inform customers about:

- State changes
- Status changes
- Success states
- Failure states
- Loading states
- Recovery opportunities
Announcements MUST NOT:

- Repeat unnecessary information
- Interrupt unnecessarily
- Describe internal technical processes
- Create excessive verbosity
- Announcements should focus on customer outcomes.


## Rationale

Visual users commonly observe changes.

Screen reader users may not be aware that anything changed.

Examples:

Visual customer sees:

- Basket count increase
- Loading spinner
- Filter selection
- Order confirmation
- Screen reader users require equivalent communication.

Without announcements:

- Actions appear unsuccessful
- Customers repeat actions
- Confidence decreases
- Abandonment increases

## Customer Goal

The customer should always understand:

- What happened
- What changed
- Whether the action succeeded
- Whether recovery is needed
- What to do next
- without searching the page.


## Poor Implementation

Customer applies a filter.

Results update silently.

No announcement occurs.

Customer cannot determine:

- Whether action worked
- How many results exist
- Whether additional action is required

## Preferred Implementation

Customer applies filter.

Announcement:

Brand filter applied. 18 products found.

The outcome is immediately understood.


## Reference Implementation

Status Announcement
Use for informational updates.

HTML:

```html
<div
    id="status"
    role="status"
>

</div>
```
JavaScript:

```js
status.textContent =
    'Item added to basket.';
```
Expected announcement:

Item added to basket.

Alert Announcement
Use for urgent information.

HTML:

```html
<div
    id="alert"
    role="alert"
>

</div>
```
JavaScript:

```js
alert.textContent =
    'Payment unsuccessful.';
```
Expected announcement:

Payment unsuccessful.

Polite Live Region
HTML:

```html
<div
    aria-live="polite"
>

</div>
```
Used when interruptions are not required.

Assertive Live Region
HTML:

```html
<div
    aria-live="assertive"
>

</div>
```
Used only for urgent situations.


## Dynamic Behaviour Example


### Customer Action

Customer adds an item to basket.


### System Behaviour

Basket quantity increases.

Basket total changes.

HTML
```html
<div
    id="basket-status"
    role="status"
>

</div>
```
JavaScript
```js
basketStatus.textContent =
    'Item added to basket. Basket now contains 3 items.';
```

### Expected Outcome

Customer understands:

- Action completed.
- Basket changed.
- Shopping can continue.

### Expected Announcement

Item added to basket. Basket now contains 3 items.


## Live Region Example

Search Results
HTML:

```html
<div
    id="results-status"
    role="status"
>

</div>
```
JavaScript:

```js
resultsStatus.textContent =
    '84 products found.';
```
Expected announcement:

84 products found.

Filter Update
JavaScript:

```js
resultsStatus.textContent =
    'Brand filter applied. 18 products found.';
```
Expected announcement:

Brand filter applied. 18 products found.

Delivery Slot Selection
HTML:

```html
<div
    id="delivery-status"
    role="status"
>

</div>
```
JavaScript:

```js
deliveryStatus.textContent =
    'Tuesday 10am to 12pm delivery slot selected.';
```
Expected announcement:

Tuesday 10am to 12pm delivery slot selected.

Announcement Taxonomy
Announcements should be categorised by importance.

Informational
Communicate routine updates.

Examples:

84 products found.

Basket total updated.

Promotion applied.

Preferred implementation:

role="status"

### Success

Communicate successful completion.

Examples:

Item added to basket.

Delivery details saved.

Payment accepted.

Preferred implementation:

- role="status"
- Warning
- Prepare customers for future action.

Examples:

Your session will expire in 2 minutes.

Delivery slot availability may change.

Preferred implementation:

- role="alert"
- Use carefully.


### Error

Communicate failures.

Examples:

Payment unsuccessful.

Enter a valid postcode.

Preferred implementation:

- role="alert"
- Loading Announcement Standards
- Loading states often communicate critical information.

Customers must understand:

- Action started
- Progress occurring
- Completion
- Search Loading
Start:

```js
status.textContent =
    'Searching products.';
```
Completion:

```js
status.textContent =
    '84 products found.';
```
Payment Loading
Start:

```js
status.textContent =
    'Processing payment.';
```
Completion:

```js
status.textContent =
    'Payment accepted.';
```
### Validation announcements

Use [the validation pattern](Section%205%3A%20Validation%20Standards.md) for a failed submission. When focus moves to the linked error summary, use its heading and content to convey the result. Associate the inline errors with their fields so that customers hear the details when they reach the controls.

For an in-place validation result that needs a status update, use a persistent polite region and avoid duplicating the same message through focus or another announcement. Reserve an interrupting alert for urgent cases where waiting would prevent recovery. See [the focus rules by transition](Section%207%3A%20Focus%20Management%20Standards.md).

Authentication Announcement Standards
Success:

```js
signinStatus.textContent =
    'Signed in successfully.';
```
Announcement:

Signed in successfully.

Failure:

```js
signinError.textContent =
    'Email address or password is incorrect.';
```
Announcement:

Email address or password is incorrect.

Basket Announcement Standards
Customer action:

Add to Basket

Announcement:

Item added to basket.

Extended:

Item added to basket. Basket now contains 3 items.

Preferred if quantity changes are meaningful.

Checkout Announcement Standards
Announcements SHOULD communicate progress.

Example:

Delivery details saved.

Payment method selected.

Order review ready.

These assist orientation during complex journeys.

Order Confirmation Announcement Standards

For a new confirmation page, use the page title and main heading to convey the result. Use a persistent status for an outcome that changes in place, such as when the order status becomes available on a pending page. Use [Order Confirmation Standards](Section%2020%3A%20Order%20Confirmation%20Standards.md) for the authoritative outcome and guest recovery.

HTML

```html
<div
    id="order-status"
    role="status"
>

</div>
```
JavaScript

```js
orderStatus.textContent =
    'Order confirmed. Order number 123456.';
```
Expected announcement:

Order confirmed. Order number 123456.


## Screen Reader Experience


### Entry

Expected announcement:

Search Results. Heading level 1.


### Navigation

Expected announcement:

Product Filters. Heading level 2.


### Interaction

Customer applies filter.

Expected announcement:

Brand filter applied.


### Success

Expected announcement:

18 products found.


### Error

Expected announcement:

Payment unsuccessful.


### Recovery

Expected announcement:

Try another payment method.


## Comparable experience across interaction modes

Visual presentation may communicate:

- Toast messages
- Loading indicators
- Result updates
- Basket updates
- Confirmation screens
Screen reader customers should receive equivalent understanding through:

- Live regions
- Status announcements
- Alert announcements
- Recovery messaging
- The communication method differs.

The customer outcome should not.

Announcement Batching Standards
Poor implementation:

```js
status.textContent =
    'Filter applied';
```

```js
status.textContent =
    'Results updated';
```

```js
status.textContent =
    '18 products found.';
```
Customers may receive multiple unnecessary announcements.

Preferred implementation:

```js
status.textContent =
    'Filter applied. 18 products found.';
```
Communicate outcomes rather than internal steps.

De-Duplication Standards
Avoid repeatedly announcing identical information.

Poor:

Basket updated.

Basket updated.

Basket updated.

Preferred:

Basket total updated to £27.40.

Only announce meaningful changes.


## Acceptance Criteria

Pass if:

- Meaningful changes communicated.
- Customers understand outcomes.
- Announcements support task completion.
- Urgent information prioritised appropriately.
- Announcements avoid unnecessary repetition.
Fail if:

- Important changes silent.
- Errors not communicated.
- Outcomes unclear.
- Announcements overwhelm customers.

## Common Anti-Patterns

Silent Updates
Result counts changing with no announcement.

Technical Announcements
Search service refreshed.
Instead announce:

- 84 products found.
- Excessive Announcements
- Announcing every internal state transition.

Repeated Announcements
Repeatedly announcing identical information.

Overuse of Assertive Regions
Interrupting customers unnecessarily.


## Testing Procedure


### Keyboard Test

Verify:

Updates remain available without mouse interaction.

### Screen Reader Test

Verify:

- Status messages announced.
- Errors announced.
- Success states announced.
- Loading states announced.

### Mobile Screen Reader Test

Verify:

- Dynamic announcements still occur.
- Announcements remain understandable.
- Touch interaction does not suppress announcements.

### Retail Scenario Test

Search for a product.
Apply a filter.
Add to basket.
Change quantity.
Choose delivery slot.
Enter payment details.
Complete order.
Pass if:

- All meaningful updates communicated.
- Customer remains informed.
- Announcements support successful completion.

## WCAG 2.2 Mapping

Supports:

- 1.3.1 Info and Relationships
- 3.2.2 On Input
- 3.3.1 Error Identification
- 3.3.3 Error Suggestion
- 4.1.2 Name, Role, Value
- 4.1.3 Status Messages

## BBC Screen Reader UX Mapping

Supports:

- Announced Content
- Loading States
- Dynamic Updates
- Error Handling
- Recovery Design
- UX Improvements

## Relationship to Later Sections

This section establishes the announcement model used throughout:

- Section 9: Search Standards
- Section 10: Filter Standards
- Section 11: Sort Standards
- Section 12: Pagination Standards
- Section 15: Basket Standards
- Section 18: Checkout Flow Standards
- Section 19: Payment Standards
- Section 20: Order Confirmation Standards
- All announcements MUST comply with the requirements defined in this section.
