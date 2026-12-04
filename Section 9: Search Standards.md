# Section 9: Search Standards

For platform-specific checks on these examples, see [web, iOS and Android pattern tests](Platform_Testing.md).

## Purpose

Search is one of the most important customer journeys in retail.

Many customers arrive with a specific objective and expect to locate products quickly and efficiently.

For sighted customers, search is supported through:

- Search suggestions
- Instant feedback
- Visual result counts
- Product thumbnails
- Promotional labels
- Search refinements
- Screen reader customers should receive equivalent information and confidence.

The objective is:

Customers should be able to search, refine, recover and discover products with confidence and efficiency.

Search should feel like a conversation rather than a form submission.


## Related Design Guide Phases

This section directly supports:

- [Phase 7: Define Search Experiences](Designing%20Audio-First%20Retail%20Experiences.md#phase-7-define-search-experiences)
- [Phase 8: Define Product Discovery Experiences](Designing%20Audio-First%20Retail%20Experiences.md#phase-8-define-product-discovery-experiences)
- [Phase 9: Define Filter Experiences](Designing%20Audio-First%20Retail%20Experiences.md#phase-9-define-filter-experiences)
- [Phase 10: Define Sorting Experiences](Designing%20Audio-First%20Retail%20Experiences.md#phase-10-define-sorting-experiences)
- [Phase 12: Define Loading Experiences](Designing%20Audio-First%20Retail%20Experiences.md#phase-12-define-loading-experiences)
- [Phase 19: Define Error Handling](Designing%20Audio-First%20Retail%20Experiences.md#phase-19-define-error-handling)
- [Phase 20: Define Retry Journeys](Designing%20Audio-First%20Retail%20Experiences.md#phase-20-define-retry-journeys)
- [Phase 21: Define Dynamic Announcements](Designing%20Audio-First%20Retail%20Experiences.md#phase-21-define-dynamic-announcements)

## Related Customer Journeys

This section applies to:

- Product Search
- Category Search
- Store Search
- Offer Search
- Product Discovery
- Product Refinement
- Search Recovery
- Search Result Navigation

## Requirement

Search experiences MUST provide:

- Search input
- Search feedback
- Search status
- Search recovery
- Search result counts
- Search result structure
Customers MUST understand:

- What is being searched
- When searching begins
- When searching completes
- How many results were found
- How to refine results
- What to do if no results exist
- Search MUST NOT rely solely on visual feedback.


### Shared results state

Treat query, applied filters, sort order, page or loaded range, and current results as one state. When the query, filter or sort changes, reset to the first page and keep other compatible selections. Pagination changes only the page or range. When the customer returns from a product, restore the prior results state and position where available.

Apply only the response that matches the latest requested state. During a failed update, keep the last successfully applied results and identify whether the attempted change was applied. Report one coherent completion update for the applied state, including the count or range where useful. See [Filter Standards](Section%2010%3A%20Filter%20Standards.md), [Sort Standards](Section%2011%3A%20Sort%20Standards.md) and [Pagination Standards](Section%2012%3A%20Pagination%20Standards.md).


## Rationale

Search is frequently a customer's first interaction with a retail service.

Poor search experiences create:

- Frustration
- Lost confidence
- Abandonment
- Increased support demand
- Customers should receive immediate confirmation that search actions produced meaningful outcomes.


## Customer Goal

The customer should always understand:

- Where to search
- What is being searched
- Whether the search worked
- How many results were found
- How to refine results
- How to recover if nothing is found
- without needing visual confirmation.


## Poor Implementation

```html
<input
    type="search"
>
```
Problems:

- No label
- No context
- No instructions
- No result feedback

## Preferred Implementation

```html
<label for="product-search">
    Search Products
</label>
```

```html
<input
    id="product-search"
    type="search"
>
```

```html
<button type="submit">
    Search
</button>
```

This fragment assumes the controls are inside the named GET form below.
Benefits:

- Clear purpose
- Explicit labelling
- Predictable interaction

## Reference Implementation

### Search form

This form submits a named product query to the host’s results route. Keep submission usable without client-side suggestions. If enhancing submission in place, preserve its normal route and use the shared results-state rules in this section.

```html
<form action="/search" method="get" role="search" aria-label="Product search">
  <label for="product-search">Search products</label>
  <input id="product-search" name="q" type="search">
  <button type="submit">Search</button>
</form>
```

Test Enter from the field and activation of the submit button. Confirm that the displayed and submitted query match.

Search Results Region
```html
<section>

    <h2>
        Search Results
    </h2>

    <p id="results-count">
        0 products found
    </p>

</section>
```
Search Status Region
```html
<div
    id="search-status"
    role="status"
>

</div>
```
This region communicates dynamic search updates.

### Search suggestions

For a short list of suggested searches, use ordinary named links or buttons the customer can reach and choose. Keep the original search form operable without selecting a suggestion. Update the visible list and its count together, and preserve focus in the search field while results arrive.

```html
<p id="suggested-searches">Suggested searches</p>
<ul aria-labelledby="suggested-searches">
    <li><a href="/search?q=semi-skimmed+milk">Semi-skimmed milk</a></li>
    <li><a href="/search?q=whole+milk">Whole milk</a></li>
</ul>
```

If the host presents interactive autocomplete inside the field, specify the combobox interaction, keyboard and touch selection, dismissal, empty results and submission of the original query. Verify out-of-order responses and the path that bypasses suggestions.


## Dynamic Behaviour Example


### Customer Action

Customer searches:

milk

### System Behaviour

Search begins.

Search completes.

Results displayed.

HTML
```html
<div
    id="search-status"
    role="status"
>

</div>
```
JavaScript
Search begins:

```js
searchStatus.textContent =
    'Searching products.';
```
Search completes:

```js
searchStatus.textContent =
    '84 products found.';
```

### Expected Outcome

Customer understands:

- Search executed
- Search succeeded
- Results available
- Expected Announcements
Start:

Searching products.

Completion:

84 products found.


## Live Region Example

Search updates should not require focus movement.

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
    '84 products found.';
```

### Expected Announcement

84 products found.

Search Refinement Example
```js
resultsStatus.textContent =
    'Brand filter applied. 18 products found.';
```
Expected announcement:

Brand filter applied. 18 products found.

No Results Example
Search failures should support recovery.

HTML
```html
<section>

    <h2>
        No Results Found
    </h2>

    <p>
        Try another search term or browse categories.
    </p>

</section>
```
Announcement
No results found.

Try another search term or browse categories.

Recovery Options
Customers SHOULD be able to:

- Modify search
- Clear filters
- Browse categories
- View recommendations
- Search Error Example
- Search services may fail.

Customers should understand:

- What happened
- What to do next
- JavaScript
```js
searchStatus.textContent =
    'Search unavailable. Please try again.';
```

### Expected Announcement

Search unavailable. Please try again.

Retry Example
Customer activates:

Search Again

Search begins:

```js
searchStatus.textContent =
    'Retrying search.';
```
Available results:

```js
searchStatus.textContent =
    '84 products found.';
```
Expected announcements:

Retrying search.

84 products found.

Product Result Example
Search results should communicate meaningful product information.

HTML
```html
<article>

    <h3>
        Co-op Semi-Skimmed Milk
    </h3>

    <p>
        £2.40
    </p>

    <p>
        In Stock
    </p>

    <button>
        Add to Basket
    </button>

</article>
```
Expected Screen Reader Experience
Co-op Semi-Skimmed Milk.

£2.40.

In Stock.

Add to Basket. Button.

Search Result Count Standards
Customers should always understand:

- How many results exist
- Whether refinement occurred
- Whether content changed
Preferred:

84 products found.

After filtering:

18 products found.

Search Loading Standards
Searches should communicate:

- Start
- Searching products.
- Completion
- 84 products found.
- Failure
- Search unavailable.
- Search Focus Standards
After search:

New Page Search
Focus SHOULD move to:

```html
<h1>
    Search Results
</h1>
```
Dynamic Search
Focus SHOULD remain on search controls.

Announcements communicate change.


## Screen Reader Experience


### Entry

Expected announcement:

Search Products. Heading level 1.


### Navigation

Expected announcement:

Search Products. Search box.


### Interaction

Customer submits search.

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

Try another search term or search again.


## Comparable experience across interaction modes

Visual presentation may communicate:

- Loading indicators
- Result counts
- Product updates
- Search suggestions
- Empty states
Screen reader customers should receive equivalent understanding through:

- Announcements
- Search status updates
- Result counts
- Structured results
- Recovery messages

## Acceptance Criteria

Pass if:

- Search field labelled.
- Search status communicated.
- Result counts communicated.
- No-results states communicated.
- Search errors communicated.
- Recovery available.
- Results structured semantically.
Fail if:

- Searches occur silently.
- Result counts unavailable.
- Recovery absent.
- Search purpose unclear.

## Common Anti-Patterns

Silent Searches
Customer submits search.

No feedback provided.

Result Count Missing
Results displayed with no indication of quantity.

Search Suggestions Without Context
Suggestions presented with no indication they exist.

No Recovery Path
No guidance when searches fail.

Visual-Only Loading Indicators
Spinner displayed with no announcement.


## Testing Procedure


### Keyboard Test

Verify:

- Search can be completed without a mouse.
- Results reachable.
- Recovery options available.

### Screen Reader Test

Verify:

- Labels announced.
- Search start announced.
- Search completion announced.
- Result count announced.
- Errors announced.

### Mobile Screen Reader Test

Verify:

- Search field accessible.
- Virtual keyboard appropriate.
- Suggestions accessible.
- Results understandable.

### Retail Scenario Test

Search for milk.
Review results.
Search for invalid product.
Recover.
Search again.
Add item to basket.
Pass if:

- Customer understands each state.
- Search progress communicated.
- Recovery supported.
- Results discoverable.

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

- Search Experiences
- Announced Content
- Dynamic Updates
- Loading States
- Recovery Design
- UX Improvements

## Relationship to Later Sections

This section establishes the search model used throughout:

- Section 10: Filter Standards
- Section 11: Sort Standards
- Section 12: Pagination Standards
- Section 13: Product Listing Standards
- Section 14: Product Detail Standards
- All search implementations MUST comply with the requirements defined in this section.
