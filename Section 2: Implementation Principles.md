# Section 2: Implementation Principles

For platform-specific checks on these examples, see [web, iOS and Android pattern tests](Platform_Testing.md).

## Purpose

This section establishes the implementation principles that govern every pattern described within this guide.

These principles act as the foundation for implementation decisions across:

- Search
- Product Discovery
- Product Comparison
- Basket Management
- Checkout
- Authentication
- Payment
- Order Confirmation
Where multiple solutions are possible, implementations SHOULD prefer the solution that best satisfies the principles defined within this section.

These principles apply to:

- UX Designers
- Accessibility Specialists
- Front-End Engineers
- QA Engineers
- Researchers
- Product Teams
- All subsequent sections assume compliance with these principles.


## Related Design Guide Phases

This section supports all phases of the Audio-First Retail Experience Design Guide.

In particular:

- [Phase 3: Define Information Architecture](Designing%20Audio-First%20Retail%20Experiences.md#phase-3-define-information-architecture)
- [Phase 4: Define Groups](Designing%20Audio-First%20Retail%20Experiences.md#phase-4-define-groups)
- [Phase 5: Define Reading Order](Designing%20Audio-First%20Retail%20Experiences.md#phase-5-define-reading-order)
- [Phase 6: Define the Non-Visual Script](Designing%20Audio-First%20Retail%20Experiences.md#phase-6-define-the-non-visual-script)
- [Phase 14: Define Validation Experiences](Designing%20Audio-First%20Retail%20Experiences.md#phase-14-define-validation-experiences)
- [Phase 15: Define Authentication Journeys](Designing%20Audio-First%20Retail%20Experiences.md#phase-15-define-authentication-journeys)
- [Phase 19: Define Error Handling](Designing%20Audio-First%20Retail%20Experiences.md#phase-19-define-error-handling)
- [Phase 21: Define Dynamic Announcements](Designing%20Audio-First%20Retail%20Experiences.md#phase-21-define-dynamic-announcements)

## Related Customer Journeys

These principles apply to all customer journeys including:

- Search
- Browse
- Product Selection
- Basket
- Checkout
- Sign In
- Registration
- Payment
- Account Management
- Order Confirmation

## Requirement

Implementations MUST:

- Prioritise native HTML
- Preserve customer context
- Communicate meaningful change
- Support recovery
- Maintain predictable focus
- Preserve semantic relationships
- Communicate dynamic updates
Implementations MUST NOT rely solely upon:

- Visual presentation
- Colour
- Position
- Animation
- Layout
- to communicate information.


## Rationale

Visual customers often gain understanding through observation.

Screen reader customers gain understanding through:

Structure

### Navigation

Announcements
Labels
Relationships
State changes
These principles help make equivalent information available across supported ways of accessing the service. Verify the outcome in the host and record any gaps.


## Customer Goal

The customer should always understand:

- What this thing is
- What it does
- What state it is in
- What changed
- What happens next
- without needing to infer information from visual presentation.


## Poor Implementation

A custom control with no accessible name.

```html
<div
    role="button"
>
    +

</div>
```
Problems:

- Meaning unclear
- State unclear
- Keyboard support uncertain
- Additional implementation required

## Preferred Implementation

```html
<button
    type="button"
>
    Add to Basket

</button>
```
Benefits:

- Native semantics
- Accessible name
- Keyboard support
- Predictable behaviour

## Reference Implementation

Native HTML First
Preferred:

```html
<button>
    Place Order
</button>
```
```html
<input
    id="email"
    type="email"
>
```
```html
<select id="delivery-method">

    <option>
        Standard Delivery
    </option>

</select>
```
```html
<fieldset>

    <legend>
        Delivery Method
    </legend>

</fieldset>
```
Avoid:

```html
<div
    role="button"
    tabindex="0"
>
    Place Order

</div>
```
unless native HTML cannot satisfy the requirement.


## Dynamic Behaviour Example


### Customer Action

The customer activates:

Add to Basket


### System Behaviour

Basket contents increase.

Customer receives confirmation.

HTML
```html
<button
    id="add-item"
>
    Add to Basket

</button>
```

```html
<div
    id="basket-status"
    role="status"
></div>
```
JavaScript
```js
const status =
    document.getElementById(
        'basket-status'
    );
```

document
    .getElementById(
        'add-item'
    )
    .addEventListener(
        'click',
        () => {
            status.textContent =
                'Item added to basket';
        }
    );

### Expected Outcome

The customer understands:

- Action succeeded
- Basket changed
- Shopping can continue

### Expected Announcement

Item added to basket.


## Live Region Example

Updates should communicate outcomes rather than internal system activity.

HTML
```html
<div
    id="results-status"
    role="status"
>

</div>
```
JavaScript
```js
resultsStatus.textContent =
    '18 products found';
```

### Expected Announcement

18 products found.

Preferred Announcement
```js
resultsStatus.textContent =
    'Brand filter applied. 18 products found.';
```
Expected announcement:

Brand filter applied. 18 products found.


## Screen Reader Experience


### Entry

Customer arrives on page.

Expected announcement:

Search Results. Heading level 1.


### Navigation

Customer navigates controls.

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

Results could not be updated.


### Recovery

Expected announcement:

Try again.


## Comparable experience across interaction modes

Visual presentation may communicate:

- Results changing
- Basket totals changing
- Errors appearing
- Success notifications
Screen reader customers should receive equivalent feedback through:

- Announcements
- State changes
- Labels
- Structure
- Dynamic updates
- The communication method may differ.

The outcome should not.

Principle Catalogue
Principle 1: Native HTML First
Use native HTML whenever possible.

Native controls provide:

- Accessible semantics
- Keyboard support
- Predictable behaviour
- Assistive technology support
- before additional development effort is required.

Principle 2: No ARIA Is Better Than Bad ARIA
Do not replace native HTML semantics with ARIA unnecessarily.

Avoid:

```html
<div
    role="heading"
    aria-level="1"
>
    Checkout

</div>
```
Prefer:

```html
<h1>
    Checkout
</h1>
```
Principle 3: Structure Before Interaction
Customers should understand context before interacting.

Provide:

- Headings
- Instructions
- Context
- before exposing controls.

Principle 4: Relationships Must Be Programmatically Available
Related controls should be grouped.

Example:

```html
<fieldset>

    <legend>
        Delivery Method
    </legend>

</fieldset>
```
Principle 5: Labels Are Mandatory
Every interactive control MUST have an accessible name.

Preferred:

```html
<label for="email">
    Email Address
</label>
```

```html
<input
    id="email"
    type="email"
>
```
Principle 6: Context Must Survive Dynamic Updates
Customers should remain oriented when content changes.

Avoid replacing page structure unnecessarily.

Principle 7: Announce Outcomes, Not Processes
Preferred:

Item added to basket.

Avoid:

Basket recalculation complete.

Principle 8: State Changes Must Be Discoverable
Customers should be able to discover:

- Selected
- Expanded
- Collapsed
- Checked
- Invalid
- Current
- states.

Principle 9: Errors Must Support Recovery
Every error should help the customer recover.

Preferred:

Enter a valid postcode, for example M1 1AA.

Principle 10: Focus Should Follow Customer Expectations
Focus should only move when it benefits customer understanding.

Avoid unexpected focus movement.

Principle 11: Every Process Requires a Beginning and an End
Customers should understand:

- Start
- Progress
- Completion
Example:

Processing payment.

Payment accepted.

Principle 12: Progressive Enhancement
Core functionality should continue working if JavaScript enhancements fail.

Principle 13: Comparable Experience
The ultimate goal.

Ask:

Does the screen reader customer receive information, confidence and control comparable to that available to a sighted customer?


## Acceptance Criteria

Pass if:

- Native HTML used where practical.
- Accessible names provided.
- Relationships exposed semantically.
- State changes discoverable.
- Dynamic updates communicated.
- Errors support recovery.
- Focus remains predictable.
- Context maintained.
Fail if:

- Visual-only information exists.
- Dynamic updates are silent.
- Focus behaves unexpectedly.
- Labels missing.
- Native controls replaced unnecessarily.

## Common Anti-Patterns

Clickable Divs
```html
<div
    role="button"
>
```
Placeholder-as-Label
```html
<input
    placeholder="Email"
>
```
Silent Updates
Results changing without communication.

Focus Theft
Unexpected focus movement.

Visual-Only Errors
Red borders without messages.

Visual-Only Loading Indicators
Spinners with no accessible equivalent.

Visual-Only Availability Information
Stock changes communicated through colour alone.


## Testing Procedure


### Keyboard Test

Verify:

- Controls reachable.
- Native interactions work.
- Focus order logical.

### Screen Reader Test

Verify:

- Labels announced.
- Relationships announced.
- Live region updates announced.
- State changes exposed.

### Mobile Screen Reader Test

Verify:

- Touch navigation works.
- Announcements remain available.
- Context preserved.

### Retail Scenario Test

Search for a product.
Apply a filter.
Add a product to basket.
Update quantity.
Continue checkout.
Pass if:

- Every meaningful change is communicated.
- Context remains stable.
- Customer remains in control.

## WCAG 2.2 Mapping

Supports:

- 1.3.1 Info and Relationships
- 1.3.2 Meaningful Sequence
- 2.4.6 Headings and Labels
- 3.2.2 On Input
- 3.3.1 Error Identification
- 4.1.2 Name, Role, Value

## BBC Screen Reader UX Mapping

Supports:

- Content Order
- Navigation Structure
- Announced Content
- State Changes
- Dynamic Updates
- Focus Behaviour
- UX Improvements

## Relationship to Later Sections

This section establishes the implementation principles used throughout:

- Section 3: Semantic Page Architecture
- Section 4: Form Architecture Standards
- Section 5: Validation Standards
- Section 6: Authentication Standards
- Section 7: Focus Management Standards
- Section 8: Announcement and Live Region Standards
- Section 9: Search Implementation Standards
- Section 10: Filter Implementation Standards
- All subsequent sections should be interpreted through the principles defined here.
