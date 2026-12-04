# Section 11: Sort Standards

For platform-specific checks on these examples, see [web, iOS and Android pattern tests](Platform_Testing.md).

## Purpose

Sorting enables customers to control the order in which products are presented.

While filtering reduces a result set, sorting changes how that result set is prioritised and explored.

Retail customers commonly sort by:

- Relevance
- Price (Low to High)
- Price (High to Low)
- Customer Rating
- Popularity
- Best Selling
- New Arrivals
- Discount Percentage
- Availability
- For sighted customers, sorting changes are often visually obvious.

Screen reader customers should receive equivalent information about:

- Current sort order
- Available sort options
- Sort changes
- The impact of sorting
The objective is:

Customers should always know how products are being ordered and when that order changes.


## Related Design Guide Phases

This section directly supports:

- [Phase 10: Define Sorting Experiences](Designing%20Audio-First%20Retail%20Experiences.md#phase-10-define-sorting-experiences)
- [Phase 12: Define Loading Experiences](Designing%20Audio-First%20Retail%20Experiences.md#phase-12-define-loading-experiences)
- [Phase 20: Define Retry Journeys](Designing%20Audio-First%20Retail%20Experiences.md#phase-20-define-retry-journeys)
- [Phase 21: Define Dynamic Announcements](Designing%20Audio-First%20Retail%20Experiences.md#phase-21-define-dynamic-announcements)

## Related Customer Journeys

This section applies to:

- Product Search
- Category Browsing
- Search Results
- Promotional Collections
- Recommendations
- Product Discovery
- Product Comparison

## Requirement

Sorting experiences MUST:

- Expose current sort order
- Expose available sort options
- Communicate sort changes
- Preserve customer context
- Announce result reordering
Customers MUST understand:

- How results are currently ordered
- What alternatives are available
- Whether sorting succeeded
- How sorting affected results
- Sorting MUST NOT occur silently.


Reset pagination when the applied sort changes. Preserve query and compatible filters, and ignore responses for a previous sort selection. Apply the [shared results state](Section%209%3A%20Search%20Standards.md).


## Rationale

Visual customers can often identify sorting changes by scanning product positions.

Screen reader customers may not immediately perceive that products have been reordered.

Without appropriate communication, customers may not understand:

- Why products moved
- Which order is active
- How to restore a previous order
- Sorting requires explicit communication.


## Customer Goal

The customer should always understand:

- Current sort order
- Available sort orders
- What changed
- Why products appear in their current sequence
- without visual inspection.


## Poor Implementation

```html
<select>

    <option>
        Price
    </option>

</select>
```
Problems:

- No label
- No context
- Current state unclear
- No status updates

## Preferred Implementation

```html
<label for="sort-results">
    Sort Results
</label>
```

```html
<select id="sort-results" name="sort">

    <option value="relevance">
        Most Relevant
    </option>

    <option value="low-high">
        Price Low to High
    </option>

    <option value="high-low">
        Price High to Low
    </option>

</select>
```
Benefits:

- Explicit control
- Clear purpose
- Predictable interaction

## Reference Implementation

Standard Sort Control
```html
<label for="sort-results">
    Sort Results
</label>
```

```html
<select
    id="sort-results"
    name="sort"
>

    <option value="relevance">
        Most Relevant
    </option>

    <option value="price-low-high">
        Price Low to High
    </option>

    <option value="price-high-low">
        Price High to Low
    </option>

    <option value="rating">
        Customer Rating
    </option>

    <option value="newest">
        New Arrivals
    </option>


</select>
```
Current Sort Indicator
```html
<p id="current-sort">
    Sorted by Most Relevant
</p>
```
Expected screen reader announcement:

Sorted by Most Relevant.


## Dynamic Behaviour Example


### Customer Action

Select:

Price Low to High


### System Behaviour

Products reordered.

Current sort updated.

HTML
```html
<div
    id="sort-status"
    role="status"
>

</div>
```
JavaScript
```js
sortStatus.textContent =
    'Sorted by Price Low to High.';
```

### Expected Outcome

Customer understands:

- Sorting succeeded
- New order active
- Results updated

### Expected Announcement

Sorted by Price Low to High.


## Live Region Example

Announcements should communicate outcomes.

HTML
```html
<div
    id="sort-status"
    role="status"
>

</div>
```
JavaScript
```js
sortStatus.textContent =
    'Results sorted by Price Low to High.';
```

### Expected Announcement

Results sorted by Price Low to High.

Extended Announcement
```js
sortStatus.textContent =
    'Results sorted by Price Low to High. 84 products available.';
```
Expected announcement:

Results sorted by Price Low to High. 84 products available.

Sort Loading Example
Sorting may trigger loading.

Start:

```js
sortStatus.textContent =
    'Sorting results.';
```
Completion:

```js
sortStatus.textContent =
    'Sorted by Customer Rating.';
```
Expected announcements:

Sorting results.

Sorted by Customer Rating.

Product Reordering Example
Customer initially views:

- 1. Product A
- 2. Product B
- 3. Product C
Sort change:

Price Low to High
Results become:

- 1. Product C
- 2. Product A
- 3. Product B
Customer should understand:

Results sorted by Price Low to High.

without needing to compare entire product sequences.

### Mobile sort controls

Prefer an inline labelled select when there is room to operate it. If sort choices genuinely need a modal, use the opener, accessible name, explicit Apply and Cancel and focus return shown in [Focus Management Standards](Section%207%3A%20Focus%20Management%20Standards.md), replacing the checkbox with a labelled sort control. Apply commits the new order, while Cancel or Escape preserves it. Keep any exposed expanded state accurate. A disclosure that leaves the background available follows a different focus model.

Combined Search and Sort Example
Customer searches:

milk
Expected announcement:

84 products found.

Customer sorts:

Price Low to High
Expected announcement:

Results sorted by Price Low to High.

Customer remains informed about both actions.

Sort Failure Example
Sorting may fail.

Customers require recovery guidance.

JavaScript
```js
sortStatus.textContent =
    'Results could not be sorted. Please try again.';
```

### Expected Announcement

Results could not be sorted. Please try again.

Retry Example
Customer retries sorting.

Start:

```js
sortStatus.textContent =
    'Retrying sort.';
```
Completion:

```js
sortStatus.textContent =
    'Results sorted by Customer Rating.';
```
Expected announcements:

Retrying sort.

Results sorted by Customer Rating.


## Screen Reader Experience


### Entry

Expected announcement:

Sort Results. Combo box.


### Navigation

Expected announcement:

Most Relevant. Selected.


### Interaction

Customer chooses:

Price Low to High.


### Success

Expected announcement:

Results sorted by Price Low to High.


### Error

Expected announcement:

Results could not be sorted.


### Recovery

Expected announcement:

Please try again.


## Comparable experience across interaction modes

Visual presentation may communicate:

- Product positions changing
- Active sort controls
- Selected sort indicators
Screen reader customers should receive equivalent understanding through:

- Sort announcements
- Sort labels
- Status messaging
- Current sort indicators
- The communication method differs.

The customer outcome should not.

Focus Standards
After sorting:

Focus SHOULD remain on the sort control.

Do not move focus:

- To results
- To page start
- To navigation
- Announcements should communicate sorting outcomes.


## Acceptance Criteria

Pass if:

- Current sort announced.
- Sort options discoverable.
- Sort changes announced.
- Sorting failures communicated.
- Retry possible.
- Focus remains predictable.
Fail if:

- Sorting occurs silently.
- Current sort unclear.
- Results reorder without explanation.
- Focus moves unexpectedly.

## Common Anti-Patterns

Silent Reordering
Products reorder without announcement.

Missing Current Sort
Customers cannot determine active sort.

Visual-Only Sort Indicators
Current sort communicated only through styling.

Focus Theft
Focus jumps after sorting.

Generic Status Messages
Updated
instead of:

Results sorted by Price Low to High.

## Testing Procedure


### Keyboard Test

Verify:

- Sort control reachable.
- Options selectable.
- Current state discoverable.

### Screen Reader Test

Verify:

- Sort label announced.
- Current sort announced.
- Updates announced.
- Errors announced.

### Mobile Screen Reader Test

Verify:

- Sort dialog usable.
- State understandable.
- Announcements occur.

### Retail Scenario Test

Search for milk.
Sort by Price Low to High.
Sort by Customer Rating.
Sort by New Arrivals.
Recover from sort failure.
Pass if:

- Customer understands every sort state.
- Result ordering communicated.
- Recovery supported.

## WCAG 2.2 Mapping

Supports:

- 1.3.1 Info and Relationships
- 2.4.6 Headings and Labels
- 3.2.2 On Input
- 3.3.2 Labels or Instructions
- 4.1.2 Name, Role, Value
- 4.1.3 Status Messages

## BBC Screen Reader UX Mapping

Supports:

- Sorting Experiences
- Announced Content
- Dynamic Updates
- Loading States
- Recovery Design
- UX Improvements

## Relationship to Later Sections

This section establishes the sorting model used throughout:

- Section 12: Pagination Standards
- Section 13: Product Listing Standards
- Section 14: Product Detail Standards
- Section 15: Basket Standards
- All sorting implementations MUST comply with the requirements defined in this section.
