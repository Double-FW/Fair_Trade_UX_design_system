# Section 12: Pagination Standards

For platform-specific checks on these examples, see [web, iOS and Android pattern tests](Platform_Testing.md).

## Purpose

Pagination enables customers to navigate large result sets efficiently.

Retail catalogues frequently contain:

- Hundreds of products
- Thousands of products
- Multiple result pages
- Dynamically loaded content
- Pagination is not simply a navigation mechanism.

Pagination is a customer orientation mechanism.

Customers should always understand:

- Where they are
- How many results exist
- How many pages exist
- What content has already been viewed
- What content remains available
The objective is:

Customers should be able to move through large result sets without losing context, orientation or control.

Pagination should provide confidence rather than uncertainty.


## Related Design Guide Phases

This section directly supports:

- [Phase 11: Define Pagination and Result Expansion](Designing%20Audio-First%20Retail%20Experiences.md#phase-11-define-pagination-and-result-expansion)
- [Phase 12: Define Loading Experiences](Designing%20Audio-First%20Retail%20Experiences.md#phase-12-define-loading-experiences)
- [Phase 19: Define Error Handling](Designing%20Audio-First%20Retail%20Experiences.md#phase-19-define-error-handling)
- [Phase 20: Define Retry Journeys](Designing%20Audio-First%20Retail%20Experiences.md#phase-20-define-retry-journeys)
- [Phase 21: Define Dynamic Announcements](Designing%20Audio-First%20Retail%20Experiences.md#phase-21-define-dynamic-announcements)

## Related Customer Journeys

This section applies to:

- Product Search
- Product Discovery
- Category Browsing
- Promotional Collections
- Product Comparison
- Product Listings

## Requirement

Pagination experiences MUST:

- Communicate result position
- Communicate available pages
- Communicate current location
- Communicate loading states
- Preserve customer context
- Support navigation predictably
Customers MUST understand:

- Which page they are currently viewing
- How many results exist
- What range of products is displayed
- How to navigate further
- Pagination MUST NOT create uncertainty.


Changing the page preserves the query, filters and sort. Match the current page marker to the displayed range and include the state in Back or product-return navigation where supported. For appended results, preserve the control or offer a predictable destination when it is removed. Apply the [shared results state](Section%209%3A%20Search%20Standards.md).


## Rationale

Visual customers can observe:

- Page numbers
- Current position
- Remaining pages
- Scroll position
- Screen reader users often cannot.

Without explicit communication, customers may not understand:

- Whether additional products exist
- Whether navigation succeeded
- Where they currently are in the result set
- Pagination requires intentional orientation support.


## Customer Goal

The customer should always understand:

- Current position
- Remaining content
- Previous content
- Available navigation options
- without needing to visually inspect the page.


## Poor Implementation

```html
<button>
    Next
</button>
```
Problems:

- No current page indicator
- No position information
- No context regarding result count
Customer does not know:

- Current page
- Total pages
- Remaining results

## Preferred Implementation

```html
<nav
    aria-label="Search Results Pagination"
>

    <p>
        Showing products 1 to 24 of 187
    </p>

    <button>
        Previous Page
    </button>

    <button>
        Next Page
    </button>


</nav>
```
Benefits:

- Position visible
- Navigation predictable
- Customer orientation maintained

## Reference Implementation

### Addressable pages and in-place loading

Use links when each results page has a URL. Preserve the query, filters and sort in the destination. The host renders the matching range and marks exactly one current page.

```html
<nav aria-label="Search results pagination">
  <p>Showing products 1 to 24 of 187</p>
  <ul>
    <li><a href="/search?q=walking+shoes&amp;sort=price-asc&amp;page=1" aria-current="page">Page 1</a></li>
    <li><a href="/search?q=walking+shoes&amp;sort=price-asc&amp;page=2">Page 2</a></li>
    <li><a href="/search?q=walking+shoes&amp;sort=price-asc&amp;page=3">Page 3</a></li>
  </ul>
</nav>
```

When a host appends results in place, use a Load more button and supply the handler. On success, add the new items in reading order, expose the updated range and preserve focus or move it to a logical destination if the last Load more control disappears. On failure, preserve the current list and offer retry. Test direct navigation, Back, in-place completion and exhaustion using [the shared search state](Section%209%3A%20Search%20Standards.md).

Result Range Example
Preferred:

Showing products 25 to 48 of 187.
This is often more meaningful than:

- Page 2 of 8.
- Both MAY be provided.

Load More Pattern
Many modern retail experiences avoid page numbers.

HTML
```html
<button
    id="load-more"
>
    Load 24 More Products

</button>
```
Expected Screen Reader Experience
Load 24 More Products. Button.

Loading State
```js
paginationStatus.textContent =
    'Loading additional products.';
```
Expected announcement:

Loading additional products.

Completion
```js
paginationStatus.textContent =
    '24 additional products loaded. 48 products now available.';
```
Expected announcement:

24 additional products loaded. 48 products now available.


## Dynamic Behaviour Example


### Customer Action

Activate:

Next Page


### System Behaviour

New results load.

HTML
```html
<div
    id="pagination-status"
    role="status"
>

</div>
```
JavaScript
```js
paginationStatus.textContent =
    'Showing products 25 to 48 of 187.';
```

### Expected Outcome

Customer understands:

- Navigation succeeded
- Results updated
- Current location changed

### Expected Announcement

Showing products 25 to 48 of 187.


## Live Region Example

Announcements should communicate customer outcomes.

HTML
```html
<div
    id="pagination-status"
    role="status"
>

</div>
```
JavaScript
```js
paginationStatus.textContent =
    'Page 2 loaded. Showing products 25 to 48 of 187.';
```

### Expected Announcement

Page 2 loaded. Showing products 25 to 48 of 187.

Infinite Scroll Example
Infinite scrolling introduces significant accessibility risks.

When used:

Customers MUST understand:

- More products loaded
- Current position
- Additional content availability
- HTML
```html
<div
    id="scroll-status"
    role="status"
>

</div>
```
JavaScript
```js
scrollStatus.textContent =
    '24 additional products loaded.';
```

### Expected Announcement

24 additional products loaded.

Mobile Pagination Example
Pagination should remain simple.

Preferred:

```html
<button>
    Load More Products
</button>
```
rather than complex page number navigation.


### Expected Announcement

Load More Products. Button.

Completion
24 additional products loaded.

No More Results Example
Customers should understand when they have reached the end.

HTML
```html
<p>
    No more products available.
</p>
```

### Expected Announcement

No more products available.

Alternative
```html
<p>
    Showing all 187 products.
</p>
```
Expected announcement:

Showing all 187 products.

Pagination Failure Example
Pagination requests may fail.

JavaScript
```js
paginationStatus.textContent =
    'Products could not be loaded. Please try again.';
```

### Expected Announcement

Products could not be loaded. Please try again.

Retry Example
Customer retries.

Start:

```js
paginationStatus.textContent =
    'Retrying.';
```
Completion:

```js
paginationStatus.textContent =
    'Page 3 loaded. Showing products 49 to 72 of 187.';
```
Expected Announcements
Retrying.

Page 3 loaded. Showing products 49 to 72 of 187.

Focus Standards
Pagination should preserve customer orientation.

Full Page Navigation
Focus SHOULD move to:

```html
<h1>
    Search Results
</h1>
```
or equivalent page heading.

Partial Updates
Focus SHOULD remain on:

- Pagination controls
- Load More control
- Announcements communicate the update.

Infinite Scroll
Focus SHOULD NOT be moved automatically.

Additional content should be announced.


## Screen Reader Experience


### Entry

Expected announcement:

Search Results Pagination. Navigation.


### Navigation

Expected announcement:

Showing products 1 to 24 of 187.


### Interaction

Customer activates:

Next Page.


### Success

Expected announcement:

Showing products 25 to 48 of 187.


### Error

Expected announcement:

Products could not be loaded.


### Recovery

Expected announcement:

Please try again.


## Comparable experience across interaction modes

Visual presentation may communicate:

- Current page
- Product positions
- Scroll position
- Remaining content
Screen reader customers should receive equivalent understanding through:

- Announcements
- Position information
- Result ranges
- Status messaging
- The communication method differs.

The customer outcome should not.

Pagination Pattern Guidance
Recommended order of preference:

- 1. Load More
- Most understandable.

2. Traditional Pagination
Acceptable when result sets are large.

3. Infinite Scroll
Use cautiously and only with clear announcements.


## Acceptance Criteria

Pass if:

- Current position communicated.
- Result ranges communicated.
- Additional content discoverable.
- Loading announced.
- End of results communicated.
- Navigation predictable.
Fail if:

- Page changes occur silently.
- Position unavailable.
- Infinite scroll loads silently.
- End of content unclear.

## Common Anti-Patterns

Silent Pagination
Results change with no communication.

Endless Infinite Scroll
Customers cannot determine:

- Position
- Progress
- Completion
- Missing Current Page
- Current location unavailable.

Focus Theft
Focus jumps unexpectedly after pagination.

Hidden End State
Customers cannot determine that all products have been viewed.


## Testing Procedure


### Keyboard Test

Verify:

- Pagination reachable.
- Pagination operable.
- Current position discoverable.

### Screen Reader Test

Verify:

- Current page announced.
- Result range announced.
- Loading announced.
- Completion announced.

### Mobile Screen Reader Test

Verify:

- Load More pattern understandable.
- Position information available.
- End-of-results communicated.

### Retail Scenario Test

Search for milk.
Navigate to page 2.
Navigate to page 3.
Return to page 2.
Switch to Load More pattern.
Reach end of results.
Pass if:

- Customer remains oriented.
- Current position understood.
- End of content discoverable.

## WCAG 2.2 Mapping

Supports:

- 1.3.1 Info and Relationships
- 1.3.2 Meaningful Sequence
- 2.4.3 Focus Order
- 2.4.4 Link Purpose
- 2.4.6 Headings and Labels
- 4.1.2 Name, Role, Value
- 4.1.3 Status Messages

## BBC Screen Reader UX Mapping

Supports:

- Pagination Experiences
- Dynamic Updates
- Loading States
- Announced Content
- Recovery Design
- Navigation Structure

## Relationship to Later Sections

This section establishes the pagination model used throughout:

- Section 13: Product Listing Standards
- Section 14: Product Detail Standards
- Section 15: Basket Standards
- All pagination implementations MUST comply with the requirements defined in this section.
