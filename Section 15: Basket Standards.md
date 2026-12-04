# Section 15: Basket Standards

For platform-specific checks on these examples, see [web, iOS and Android pattern tests](Platform_Testing.md).

## Purpose

The basket represents the transition from product discovery to purchase intent.

A customer's basket should provide:

- Confidence
- Control
- Transparency
- Recovery options
Customers use the basket to:

- Review selected products
- Update quantities
- Remove unwanted products
- Compare costs
- Apply promotions
- Review delivery impacts
- Prepare for checkout
For sighted customers, basket state changes are often communicated visually through:

- Quantity updates
- Price changes
- Promotional highlights
- Stock warnings
- Visual confirmations
- Screen reader customers should receive equivalent information and confidence.

The objective is:

Customers should always understand what is in their basket, how it has changed, what it costs and what actions are available.


## Related Design Guide Phases

This section directly supports:

- [Phase 13: Define Basket Behaviour](Designing%20Audio-First%20Retail%20Experiences.md#phase-13-define-basket-behaviour)
- Phase 15: Checkout Preparation
- [Phase 19: Define Error Handling](Designing%20Audio-First%20Retail%20Experiences.md#phase-19-define-error-handling)
- [Phase 20: Define Retry Journeys](Designing%20Audio-First%20Retail%20Experiences.md#phase-20-define-retry-journeys)
- [Phase 21: Define Dynamic Announcements](Designing%20Audio-First%20Retail%20Experiences.md#phase-21-define-dynamic-announcements)

## Related Customer Journeys

This section applies to:

- Product Discovery
- Product Selection
- Basket Building
- Quantity Management
- Promotion Application
- Delivery Planning
- Checkout Preparation

## Requirement

Every basket MUST communicate:

- Basket contents
- Product quantities
- Product prices
- Basket total
- Availability issues
- Promotion impacts
- Available actions
Customers MUST understand:

- What has been added
- What has been removed
- What has changed
- What the basket currently costs
- What actions can be taken
- without relying upon visual inspection.


## Rationale

The basket is frequently where purchase confidence is established or lost.

Customers should never need to guess:

- Whether an item was added
- Whether a quantity changed
- Whether a promotion worked
- Whether delivery affects pricing
- Whether products remain available
- The basket must provide transparency.


## Customer Goal

The customer should always understand:

- Basket contents
- Quantity of each item
- Current basket value
- Delivery implications
- Available next actions
- without needing sighted assistance.


## Poor Implementation

```html
<div class="basket">

    <span>Milk</span>

    <button>+</button>

</div>
```
Problems:

- Quantity unclear
- Price absent
- Action ambiguous
- Product information incomplete

## Preferred Implementation

```html
<article>

    <h2>
        Co-op Semi-Skimmed Milk
    </h2>

    <p>
        Quantity: 2
    </p>

    <p>
        £4.80
    </p>

    <button type="button" aria-label="Increase Quantity: Co-op Semi-Skimmed Milk">
        Increase Quantity
    </button>

    <button type="button" aria-label="Remove Item: Co-op Semi-Skimmed Milk">
        Remove Item
    </button>

</article>
```
Benefits:

- Product identifiable
- Quantity explicit
- Pricing available
- Actions understandable

## Reference Implementation

Basket Item
```html
<article>

    <h2>
        Co-op Semi-Skimmed Milk
    </h2>

    <p>
        Quantity: 2
    </p>

    <p>
        Unit Price: £2.40
    </p>

    <p>
        Item Total: £4.80
    </p>

</article>
```
Basket Summary
```html
<section>

    <h2>
        Basket Summary
    </h2>

    <p>
        4 Items
    </p>

    <p>
        Basket Total £18.40
    </p>

</section>
```
Expected announcement:

Basket Summary. Heading level 2.

4 Items.

Basket Total £18.40.

Checkout Button
```html
<button>
    Proceed to Checkout
</button>
```
Preferred over:

```html
<button>
    Continue
</button>
```
The outcome should be explicit.

Quantity Management Standards

Use a unique field ID for every basket line. Include the line item or variant in the accessible name of repeated quantity and removal controls, while retaining their visible wording. After removing a line, move focus to the equivalent action on the next line, the previous line if there is no next line, or the empty-basket heading if none remain. Announce the outcome without repeating information already conveyed by focus.

Customers should understand quantity changes immediately.

Quantity Control
```html
<label for="quantity-milk">
    Quantity
</label>
```

```html
<input
    id="quantity-milk"
    aria-label="Quantity for Co-op Semi-Skimmed Milk"
    type="number"
    min="1"
    value="2"
>
```
Expected announcement:

Quantity for Co-op Semi-Skimmed Milk. Spin button. 2.

Quantity Buttons
```html
<button type="button" aria-label="Increase Quantity: Co-op Semi-Skimmed Milk">
    Increase Quantity
</button>
```

```html
<button type="button" aria-label="Decrease Quantity: Co-op Semi-Skimmed Milk">
    Decrease Quantity
</button>
```
Actions should always describe outcomes.


## Dynamic Behaviour Example


### Customer Action

Increase quantity from:

2

to:

3


### System Behaviour

Quantity changes.

Basket value changes.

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
    'Quantity updated to 3. Basket total £21.20.';
```

### Expected Outcome

Customer understands:

- Quantity changed
- Basket total changed
- Basket updated successfully

### Expected Announcement

Quantity updated to 3. Basket total £21.20.


## Live Region Example

Basket changes should be announced without moving focus.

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
    'Co-op Semi-Skimmed Milk added to basket.';
```

### Expected Announcement

Co-op Semi-Skimmed Milk added to basket.

Removal Example
```js
basketStatus.textContent =
    'Co-op Semi-Skimmed Milk removed from basket.';
```
Expected announcement:

Co-op Semi-Skimmed Milk removed from basket.

Promotion Code Standards
Customers should understand:


### Success

Failure
Discount value
HTML
```html
<label for="promotion-code">
    Promotion Code
</label>
```

```html
<input
    id="promotion-code"
    type="text"
>
```
Successful Application
```js
basketStatus.textContent =
    'Promotion applied. £10 discount added.';
```
Expected announcement:

Promotion applied. £10 discount added.

Failed Application
```js
basketStatus.textContent =
    'Promotion code expired.';
```
Expected announcement:

Promotion code expired.

Availability Changes
Stock levels may change while items remain in the basket.

Customers should be informed.

Example
```js
basketStatus.textContent =
    'Co-op Semi-Skimmed Milk is now unavailable.';
```
Expected announcement:

Co-op Semi-Skimmed Milk is now unavailable.


### Recovery

```js
basketStatus.textContent =
    'View similar products.';
```
Expected announcement:

View similar products.

Delivery Impact Standards
The basket should support delivery planning.

Example
```html
<section>

    <h2>
        Delivery Summary
    </h2>

    <p>
        Eligible for Next Day Delivery
    </p>

</section>
```
Expected announcement:

Eligible for Next Day Delivery.

Delivery Cost Example
```html
<p>
    Delivery Cost £4.99
</p>
```
Customers should understand delivery impacts before checkout.

### Save for later

Keep repeated basket actions distinguishable. This host-integrated example represents two variants. Use unique basket-line identifiers to bind the controls to their respective actions.

```html
<button type="button" data-line="shoe-blue-7" aria-label="Save for Later: blue walking shoes, size 7">
  Save for Later
</button>
<button type="button" data-line="shoe-blue-8" aria-label="Save for Later: blue walking shoes, size 8">
  Save for Later
</button>
<p id="basket-update" role="status"></p>
```

Only move the line after the host confirms the action. Update the correct item, quantity and basket total, then report the outcome. If the action removes the active line, apply this section’s removal focus rule. Provide a way to restore the item and keep other valid lines intact. Verify repeated actions with keyboard, a screen-reader controls list and supported speech input.

Empty Basket Standards
Empty states must support recovery.

HTML
```html
<section>

    <h2>
        Your Basket Is Empty
    </h2>

    <p>
        Browse products to start shopping.
    </p>

</section>
```

### Expected Announcement

Your Basket Is Empty.

Browse products to start shopping.

Basket Persistence Standards
Customers should understand if baskets persist between sessions.

Example
```html
<p>
    Your basket has been saved.
</p>
```
Expected announcement:

Your basket has been saved.


## Screen Reader Experience


### Entry

Expected announcement:

Basket. Heading level 1.


### Navigation

Expected announcement:

Basket Summary. Heading level 2.


### Interaction

Customer increases quantity.

Expected announcement:

Quantity updated to 3.


### Success

Expected announcement:

Item added to basket.


### Error

Expected announcement:

Product unavailable.


### Recovery

Expected announcement:

View similar products.


## Comparable experience across interaction modes

Visual presentation may communicate:

- Basket updates
- Quantity changes
- Promotions
- Stock warnings
- Basket totals
Screen reader customers should receive equivalent understanding through:

- Announcements
- Status messages
- Product structure
- Dynamic updates
- The communication method differs.

The customer outcome should not.

Basket Structure Standards
Recommended order:

Basket Heading

Basket Summary

Basket Items

Promotions

Delivery Summary

Basket Total

Checkout Action
This order supports review before commitment.


## Acceptance Criteria

Pass if:

- Basket contents available.
- Quantities understandable.
- Prices available.
- Totals communicated.
- Promotions announced.
- Stock changes communicated.
- Empty basket state supported.
- Checkout action explicit.
Fail if:

- Basket changes occur silently.
- Prices unavailable.
- Totals unclear.
- Actions ambiguous.

## Common Anti-Patterns

Silent Add-To-Basket
Customer does not know action succeeded.

Price Changes Without Explanation
Quantity Changes Without Notification
Hidden Promotion Effects
Empty Basket Without Recovery Path
Ambiguous Actions
Update
instead of:

Update Basket

## Testing Procedure


### Keyboard Test

Verify:

- Basket reachable.
- Quantity changes possible.
- Items removable.

### Screen Reader Test

Verify:

- Item information announced.
- Quantity changes announced.
- Total updates announced.
- Promotions announced.

### Mobile Screen Reader Test

Verify:

- Basket understandable.
- Quantity controls usable.
- Checkout discoverable.

### Retail Scenario Test

Add product to basket.
Add second product.
Change quantity.
Apply promotion.
Remove product.
Save product for later.
Proceed to checkout.
Pass if:

- Customer understands every basket state.
- Basket supports confident decision-making.
- Recovery available throughout.

## WCAG 2.2 Mapping

Supports:

- 1.3.1 Info and Relationships
- 1.3.2 Meaningful Sequence
- 2.4.6 Headings and Labels
- 3.2.2 On Input
- 3.3.2 Labels or Instructions
- 4.1.2 Name, Role, Value
- 4.1.3 Status Messages

## BBC Screen Reader UX Mapping

Supports:

- Basket Behaviour
- Dynamic Updates
- Recovery Design
- Announced Content
- State Changes
- UX Improvements

## Relationship to Later Sections

This section establishes the basket model used throughout:

- Section 16: Delivery Selection Standards
- Section 17: Order Summary Standards
- Section 18: Checkout Flow Standards
- Section 19: Payment Standards
- All basket implementations MUST comply with the requirements defined in this section.
