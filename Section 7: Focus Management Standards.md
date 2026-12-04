# Section 7: Focus Management Standards

For platform-specific checks on these examples, see [web, iOS and Android pattern tests](Platform_Testing.md).

## Purpose

Focus management is one of the most critical aspects of an audio-first retail experience.

For keyboard and screen reader users, focus represents:

- Current location
- Current task
- Current context
- Available actions
Unexpected focus behaviour can be disorientating and may prevent customers from completing tasks independently.

Poor focus management frequently causes:

- Lost context
- Navigation confusion
- Abandoned journeys
- Duplicate actions
- Failed transactions
- This section defines focus management standards for retail experiences.

The objective is:

Customers should always know where they are, why they are there and what they can do next.


## Related Design Guide Phases

This section directly supports:

- [Phase 4: Define Groups](Designing%20Audio-First%20Retail%20Experiences.md#phase-4-define-groups)
- [Phase 5: Define Reading Order](Designing%20Audio-First%20Retail%20Experiences.md#phase-5-define-reading-order)
- [Phase 11: Define Pagination and Result Expansion](Designing%20Audio-First%20Retail%20Experiences.md#phase-11-define-pagination-and-result-expansion)
- [Phase 12: Define Loading Experiences](Designing%20Audio-First%20Retail%20Experiences.md#phase-12-define-loading-experiences)
- [Phase 14: Define Validation Experiences](Designing%20Audio-First%20Retail%20Experiences.md#phase-14-define-validation-experiences)
- [Phase 15: Define Authentication Journeys](Designing%20Audio-First%20Retail%20Experiences.md#phase-15-define-authentication-journeys)
- [Phase 19: Define Error Handling](Designing%20Audio-First%20Retail%20Experiences.md#phase-19-define-error-handling)
- [Phase 20: Define Retry Journeys](Designing%20Audio-First%20Retail%20Experiences.md#phase-20-define-retry-journeys)
- [Phase 21: Define Dynamic Announcements](Designing%20Audio-First%20Retail%20Experiences.md#phase-21-define-dynamic-announcements)

## Related Customer Journeys

This section applies to:

- Search
- Product Discovery
- Product Listings
- Filters
- Basket Management
- Authentication
- Checkout
- Payment
- Order Confirmation
- Account Management

## Requirement

Focus MUST:

- Be visible
- Be predictable
- Remain under customer control
- Follow logical task progression
- Support recovery
Focus MUST NOT:

- Move unexpectedly
- Disappear
- Become trapped unintentionally
- Jump without explanation
- Customers should never need to guess where focus is located.


### Choose feedback by transition

| Transition | Focus | Feedback |
|---|---|---|
| Navigation to another page or checkout step | Use normal page navigation or place focus at the new main heading when using client-side routing. | Set the page title and heading to identify the destination. |
| In-place update that leaves the active control usable | Keep focus on that control. | Use one persistent status for a meaningful result, such as a changed count or total. |
| Failed submission with errors to correct | Move to a linked error summary where appropriate. | Give each field a visible, programmatically associated error. Avoid an additional live announcement of the same summary. |
| Active control disappears | Move focus to the next logical control or a meaningful heading. | Convey the outcome and the available next action. |

Apply the [announcement rules](Section%208%3A%20Announcement%20and%20Live%20Region%20Standards.md) and [validation examples](Section%205%3A%20Validation%20Standards.md).


## Rationale

Sighted users can often recover from focus problems because they can visually inspect the page.

Screen reader and keyboard users rely heavily upon focus to understand:

- Current location
- Current task
- State changes
- Navigation progress
- When focus behaves unexpectedly, customers may lose their place in the journey entirely.


## Customer Goal

The customer should always understand:

- Where focus currently is
- Why focus moved
- What actions are now available
- How to continue
- without needing to search the page.


## Poor Implementation

Customer applies a product filter.

Focus unexpectedly moves to the top of the page.

```js
window.scrollTo(0,0);
```
```js
document.body.focus();
```
Problems:

- Context lost
- Task interrupted
- Customer disoriented

## Preferred Implementation

Customer applies a product filter.

Focus remains on the filter.

Only results update.

```js
resultsStatus.textContent =
    '18 products found';
```
Benefits:

- Context retained
- Task uninterrupted
- Orientation preserved

## Reference Implementation

Search Results Page
```html
<input
    id="coop"
    type="checkbox"
>
```

```html
<label for="coop">
    Co-op
</label>
```

```html
<div
    id="results-status"
    role="status"
>

</div>
```
Customer selects filter.

Focus remains:

```html
<input
    id="coop"
>
```
Results update through status messaging rather than focus movement.

Validation Summary Focus
After form submission, focus MAY move to the error summary.

```html
<div
    id="error-summary"
    tabindex="-1"
>

    <h2>
        There is a problem
    </h2>


</div>
```
JavaScript

```js
errorSummary.focus();
```
This helps customers discover validation issues immediately.

### Named modal with Apply and Cancel

**Example maturity: standalone demonstration.** This standalone demonstration filters a small, preloaded result set. It updates visibility and an external status only after Apply. Escape and Cancel leave the applied filter unchanged.

```html
<button id="open-filters" type="button">Filters</button>
<dialog id="filter-dialog" aria-labelledby="filter-title">
  <h2 id="filter-title">Product filters</h2>
  <form method="dialog">
    <label><input id="in-stock-only" type="checkbox" autofocus> In stock only</label>
    <button type="submit" value="apply">Apply filters</button>
    <button type="submit" value="cancel">Cancel</button>
  </form>
</dialog>
<p id="filter-result" role="status">2 results</p>
<ul>
  <li>Black walking shoes — in stock</li>
  <li id="out-of-stock">Blue walking shoes — out of stock</li>
</ul>
<script>
  const opener = document.querySelector('#open-filters');
  const dialog = document.querySelector('#filter-dialog');
  const draft = document.querySelector('#in-stock-only');
  const outOfStock = document.querySelector('#out-of-stock');
  const result = document.querySelector('#filter-result');
  let applied = false;

  opener.addEventListener('click', () => {
    draft.checked = applied;
    dialog.returnValue = '';
    dialog.showModal();
  });

  dialog.addEventListener('close', () => {
    if (dialog.returnValue === 'apply') {
      applied = draft.checked;
      outOfStock.hidden = applied;
      const message = applied ? 'In stock only applied. 1 result.' : 'All stock states. 2 results.';
      if (result.textContent !== message) result.textContent = message;
    }
    opener.focus();
  });
</script>
```

The native modal keeps background controls inert while it is open. For host integration, apply the shared discovery-state rules and announce the actual applied results. If the opener disappears, focus a logical equivalent. Check entry, Tab and Shift+Tab, Apply, Cancel, Escape, and focus return with keyboard and supported assistive technology. A non-modal drawer needs a separate interaction model that allows access to background controls.


## Dynamic Behaviour Example


### Customer Action

Customer applies a filter.


### System Behaviour

Results update.

Focus remains on the selected filter.

HTML
```html
<input
    id="in-stock"
    type="checkbox"
>
```

```html
<label for="in-stock">
    In Stock
</label>
```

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
    '11 products found';
```

### Expected Outcome

Customer:

- Remains on current control
- Understands results changed
- Continues filtering if desired

### Expected Announcement

11 products found.


## Live Region Example

Updates should normally be communicated without moving focus.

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
    'Item added to basket.';
```
Expected announcement:

Item added to basket.

Focus remains on:

Add to Basket. Button.

Focus Movement Rules
Focus SHOULD Move
Error Summary
After validation failure.

Dialog Open
Move into dialog.

Dialog Close
Return to triggering control.

New Page Load
Move to page heading.

Authentication Success
Move to destination page heading.

Order Confirmation
Move to order confirmation heading.

Focus SHOULD NOT Move
Filter Changes
Sorting Changes
Basket Updates
Search Suggestions
Product Availability Updates
Promotion Code Success
Result Count Updates
These changes should use announcements rather than focus movement.


## Screen Reader Experience


### Entry

Expected announcement:

Checkout. Heading level 1.

Focus lands on page heading.


### Navigation

Expected announcement:

Customer Details. Heading level 2.


### Interaction

Customer applies filter.

Focus remains:

In Stock. Checked.


### Success

Expected announcement:

Item added to basket.

Focus remains:

Add to Basket. Button.


### Error

Expected announcement:

There is a problem.

Focus moves to error summary.


### Recovery

Customer reviews error list and returns to fields.


## Comparable experience across interaction modes

Visual presentation may help customers maintain awareness of:

- Current location
- Current task
- Current state
- through visual observation.

Screen reader users require predictable focus behaviour to achieve equivalent understanding.

Focus acts as a navigation anchor.

Unexpected focus movement can be equivalent to relocating a customer within a store without explanation.

Pagination Example
Incorrect Behaviour
Customer activates:

Next Page

Focus jumps to top navigation.

Preferred Behaviour
Customer activates:

Next Page

Announcement:

Loading page 2.

Completion:

Showing products 25 to 48 of 187.

Focus moves:

```html
<h1>
    Search Results
</h1>
```
only if full-page navigation occurred.

For partial updates:

Focus should remain where customer initiated the action.

Authentication Example
Sign-In Failure
Focus moves:

```html
<div id="signin-errors" tabindex="-1">
    <h2>There is a problem</h2>
    <p>Email address or password is incorrect.</p>
</div>
```
In the host, move focus to the visible summary after a failed submission, without also issuing a duplicate assertive announcement. Keep the original field values and provide a route to correct them.

Expected feedback includes:

There is a problem. Email address or password is incorrect.

Sign-In Success
Focus lands on:

```html
<h1>
    Account Overview
</h1>
```
Expected announcement:

Account Overview. Heading level 1.

Mobile Focus Considerations
Mobile screen reader users rely heavily on linear navigation.

Focus changes should be minimal.

Mobile implementations SHOULD:

- Preserve context
- Avoid focus theft
- Avoid automatic scrolling
- Maintain task continuity
- Particular care should be taken during checkout.


## Acceptance Criteria

Pass if:

- Focus always visible.
- Focus remains predictable.
- Context maintained.
- Dialogs manage focus correctly.
- Error summaries manage focus correctly.
- Dynamic updates do not steal focus.
- Customers can continue tasks efficiently.
Fail if:

- Focus disappears.
- Focus moves unexpectedly.
- Customers lose orientation.
- Dialog focus escapes.
- Error summaries not reachable.

## Common Anti-Patterns

Focus Theft
```js
field.focus();
```
without customer expectation.

Automatic Page Jumps
```js
window.scrollTo(0,0);
```
after filter changes.

Lost Focus
Removing focused elements from the DOM.

Focus Traps
Keyboard users unable to leave components.

Silent Focus Movement
Focus changing with no explanation.


## Testing Procedure


### Keyboard Test

Verify:

- Focus always visible.
- Logical progression.
- No traps.
- No disappearing focus.

### Screen Reader Test

Verify:

- Focus location clear.
- Dialogs trap focus appropriately.
- Error summaries reachable.
- Focus restoration works.

### Mobile Screen Reader Test

Verify:

- Focus remains predictable.
- Task progression understandable.
- Scrolling does not disrupt navigation.

### Retail Scenario Test

Search for a product.
Apply filters.
Add to basket.
Open delivery slot dialog.
Close dialog.
Enter invalid checkout data.
Recover from errors.
Complete checkout.
Pass if:

- Customer remains oriented.
- Focus supports task completion.
- No unexpected focus movement occurs.

## WCAG 2.2 Mapping

Supports:

- 1.3.2 Meaningful Sequence
- 2.1.1 Keyboard
- 2.4.3 Focus Order
- 2.4.7 Focus Visible
- 3.2.1 On Focus
- 3.2.2 On Input
- 4.1.2 Name, Role, Value

## BBC Screen Reader UX Mapping

Supports:

- Content Order
- Focus Behaviour
- Dynamic Updates
- Error Handling
- Recovery Design
- UX Improvements

## Relationship to Later Sections

This section establishes the focus management model used throughout:

- Section 8: Announcement and Live Region Standards
- Section 9: Search Standards
- Section 10: Filter Standards
- Section 12: Pagination Standards
- Section 15: Basket Standards
- Section 18: Checkout Flow Standards
- Section 20: Order Confirmation Standards
- All focus behaviour MUST comply with the requirements defined in this section.
