# Section 10: Filter Standards

For platform-specific checks on these examples, see [web, iOS and Android pattern tests](Platform_Testing.md).

## Purpose

Filters allow customers to reduce large product catalogues into manageable sets of relevant results.

Filtering is one of the most frequently used retail interactions.

Customers commonly filter by:

- Brand
- Price
- Availability
- Dietary requirements
- Product category
- Size
- Colour
- Delivery options
- Customer ratings
For sighted customers, filters are often supported by:

- Checkboxes
- Chips
- Pills
- Side panels
- Visual counts
- Active filter indicators
- Screen reader customers should receive equivalent information and control.

The objective is:

Customers should understand what filters are available, what filters are active, how filters affect results and how filters can be removed.

Filtering should feel predictable and transparent.


## Related Design Guide Phases

This section directly supports:

- [Phase 9: Define Filter Experiences](Designing%20Audio-First%20Retail%20Experiences.md#phase-9-define-filter-experiences)
- [Phase 10: Define Sorting Experiences](Designing%20Audio-First%20Retail%20Experiences.md#phase-10-define-sorting-experiences)
- [Phase 12: Define Loading Experiences](Designing%20Audio-First%20Retail%20Experiences.md#phase-12-define-loading-experiences)
- [Phase 19: Define Error Handling](Designing%20Audio-First%20Retail%20Experiences.md#phase-19-define-error-handling)
- [Phase 20: Define Retry Journeys](Designing%20Audio-First%20Retail%20Experiences.md#phase-20-define-retry-journeys)
- [Phase 21: Define Dynamic Announcements](Designing%20Audio-First%20Retail%20Experiences.md#phase-21-define-dynamic-announcements)

## Related Customer Journeys

This section applies to:

- Product Search
- Product Discovery
- Category Browsing
- Search Results
- Promotional Collections
- Product Comparison
- Basket Building

## Requirement

Filtering experiences MUST:

- Clearly identify available filters
- Clearly identify active filters
- Clearly communicate result changes
- Support filter removal
- Support filter reset
- Preserve customer context
- Announce meaningful changes
Customers MUST understand:

- Which filters are available
- Which filters are active
- Why results changed
- How to remove filters
- How to restore the original result set
- Filtering MUST NOT rely solely upon visual indicators.


Keep selected filters separate from the last successfully applied filter state until the results update succeeds. If the update fails, identify what is still applied and offer a way to retry or revise the selection. Apply the [shared results state](Section%209%3A%20Search%20Standards.md).


## Rationale

Filtering fundamentally changes the result set.

Without clear communication, customers may not understand:

- Why products disappeared
- Why product counts changed
- Why results look different
- Which filters are currently active
- This creates confusion and increases abandonment.


## Customer Goal

The customer should always understand:

- What filters exist
- What each filter does
- Which filters are active
- How to remove filters
- How filtering affects results
- without visually inspecting the page.


## Poor Implementation

**Example maturity: poor example.** This deliberately incomplete control illustrates an anti-pattern.

```html
<input
    type="checkbox"
>
```

```html
<label>
    In Stock
</label>
```
Problems:

- No context
- No grouping
- No active filter summary
- No result feedback

## Preferred Implementation

```html
<fieldset>

    <legend>
        Availability
    </legend>

    <input
        id="in-stock"
        type="checkbox"
        name="availability"
        value="in-stock"
    >

    <label for="in-stock">
        In Stock
    </label>

</fieldset>
```
Benefits:

- Clear grouping
- Explicit relationship
- Better navigation
- Clear purpose

## Reference Implementation

Availability Filter
```html
<fieldset>

    <legend>
        Availability
    </legend>

    <input
        id="in-stock"
        type="checkbox"
        name="availability"
        value="in-stock"
    >

    <label for="in-stock">
        In Stock
    </label>

    <input
        id="out-of-stock"
        type="checkbox"
        name="availability"
        value="out-of-stock"
    >

    <label for="out-of-stock">
        Out of Stock
    </label>

</fieldset>
```
Brand Filter
```html
<fieldset>

    <legend>
        Brand
    </legend>

    <input
        id="coop"
        type="checkbox"
        name="brand"
        value="coop"
    >

    <label for="coop">
        Co-op
    </label>

    <input
        id="tesco"
        type="checkbox"
        name="brand"
        value="tesco"
    >

    <label for="tesco">
        Tesco
    </label>

</fieldset>
```
Price Filter
```html
<fieldset>

    <legend>
        Price Range
    </legend>

    <input
        id="under-five"
        type="checkbox"
        name="price"
        value="under-five"
    >

    <label for="under-five">
        Under £5
    </label>

</fieldset>
```
Active Filter Summary
Customers should be able to identify active filters quickly.

```html
<section>

    <h2>
        Active Filters
    </h2>

    <ul>

        <li>
            Brand: Co-op
        </li>

        <li>
            Availability: In Stock
        </li>

    </ul>

</section>
```
Expected Screen Reader Experience
Active Filters. Heading level 2.

Brand: Co-op.

Availability: In Stock.


## Dynamic Behaviour Example


### Customer Action

Select:

In Stock


### System Behaviour

Results update.

Customer remains on the filter.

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
    '11 products found.';
```

### Expected Outcome

Customer understands:

- Filter applied
- Result count changed
- Filtering succeeded

### Expected Announcement

11 products found.


## Live Region Example

Announcements should communicate outcomes.

HTML
```html
<div
    id="filter-status"
    role="status"
>

</div>
```
JavaScript
```js
filterStatus.textContent =
    'In Stock filter applied. 11 products found.';
```

### Expected Announcement

In Stock filter applied. 11 products found.

Filter Removal Example
Customers MUST be able to remove active filters.

HTML
```html
<button
    type="button"
>
    Remove In Stock Filter

</button>
```
JavaScript
```js
filterStatus.textContent =
    'In Stock filter removed. 84 products found.';
```

### Expected Announcement

In Stock filter removed. 84 products found.

Clear All Filters Example
Customers SHOULD be able to remove all filters at once.

HTML
```html
<button
    type="button"
>
    Clear All Filters

</button>
```
JavaScript
```js
filterStatus.textContent =
    'All filters removed. 84 products found.';
```

### Expected Announcement

All filters removed. 84 products found.

Filter Count Example
Where practical, filter counts SHOULD be exposed.

```html
<label for="coop">
    Co-op (18)
</label>
```
Expected announcement:

Co-op. 18 products available.

This helps customers make informed choices.

### Mobile filter modal

Use the complete named modal in [Focus Management Standards](Section%207%3A%20Focus%20Management%20Standards.md) when filters genuinely block the background task. Display the current applied filters on return. Update results only after Apply where the panel uses draft changes. Cancel and Escape preserve the applied state. If the host uses a non-modal drawer, keep background access available and document its own focus and close behaviour.

Filter Loading Example
Filtering frequently causes loading states.

Start:

```js
filterStatus.textContent =
    'Applying filter.';
```
Completion:

```js
filterStatus.textContent =
    '18 products found.';
```
Preferred Combined Announcement
```js
filterStatus.textContent =
    'Brand filter applied. 18 products found.';
```
This is more concise and customer-focused.

No Results Example
Filters may reduce results to zero.

HTML
```html
<section>

    <h2>
        No Matching Products
    </h2>

    <p>
        Remove one or more filters to view additional products.
    </p>

</section>
```

### Expected Announcement

No matching products.

Remove one or more filters to view additional products.


## Screen Reader Experience


### Entry

Expected announcement:

Product Filters. Heading level 2.


### Navigation

Expected announcement:

Brand. Group.

Co-op. Checkbox.


### Interaction

Customer applies filter.

Expected announcement:

In Stock filter applied.


### Success

Expected announcement:

11 products found.


### Error

Expected announcement:

Filters could not be updated.


### Recovery

Expected announcement:

Try again or clear filters.


## Comparable experience across interaction modes

Visual presentation may communicate:

- Checked filters
- Result counts
- Active filter chips
- Empty state messaging
Screen reader customers should receive equivalent understanding through:

- Announcements
- Status messages
- Active filter summaries
- Structured navigation
- The communication method differs.

The customer outcome should not.

Focus Standards
After filtering:

Focus SHOULD remain on the filter control.

Do not move focus:

- To results
- To page top
- To navigation
- Announcements should communicate changes.

Focus movement should not.


## Acceptance Criteria

Pass if:

- Filters grouped semantically.
- Active filters discoverable.
- Result changes announced.
- Filter removal possible.
- Clear-all functionality available.
- No-results state communicated.
- Focus remains predictable.
Fail if:

- Filters change results silently.
- Active filters hidden.
- Filter removal unavailable.
- Focus moves unexpectedly.

## Common Anti-Patterns

Silent Filter Updates
Results change without announcement.

Visual-Only Active Filters
Active filters indicated only through colour.

Hidden Clear-All Function
Customers cannot easily restore results.

Focus Theft
Focus moves after each filter interaction.

No Result Counts
Customers unable to determine filtering impact.


## Testing Procedure


### Keyboard Test

Verify:

- Filters reachable.
- Filters operable.
- Filter removal possible.

### Screen Reader Test

Verify:

- Filter groups announced.
- Active filters discoverable.
- Result updates announced.
- Clear-all filters reachable.

### Mobile Screen Reader Test

Verify:

- Filter dialog usable.
- Focus behaviour predictable.
- Filter state understandable.

### Retail Scenario Test

Search for milk.
Apply availability filter.
Apply brand filter.
Remove brand filter.
Clear all filters.
Recover from no-results state.
Pass if:

- Customer understands every state change.
- Results remain understandable.
- Recovery is available.

## WCAG 2.2 Mapping

Supports:

- 1.3.1 Info and Relationships
- 2.4.3 Focus Order
- 2.4.6 Headings and Labels
- 3.2.2 On Input
- 3.3.2 Labels or Instructions
- 4.1.2 Name, Role, Value
- 4.1.3 Status Messages

## BBC Screen Reader UX Mapping

Supports:

- Filter Experiences
- Dynamic Updates
- Loading States
- Announced Content
- Recovery Design
- UX Improvements

## Relationship to Later Sections

This section establishes the filtering model used throughout:

- Section 11: Sort Standards
- Section 12: Pagination Standards
- Section 13: Product Listing Standards
- Section 14: Product Detail Standards
- Section 15: Basket Standards
- Filtering implementations MUST comply with the requirements defined in this section.
