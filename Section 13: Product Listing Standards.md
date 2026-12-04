# Section 13: Product Listing Standards

For platform-specific checks on these examples, see [web, iOS and Android pattern tests](Platform_Testing.md).

## Purpose

Product listings are the primary mechanism by which customers evaluate available products.

Once customers have:

- Searched
- Filtered
- Sorted
- Navigated product results
- they must be able to understand and compare products efficiently.

For sighted customers, product listings frequently communicate information using:

- Product imagery
- Typography
- Badges
- Pricing emphasis
- Visual grouping
- Promotional labelling
Screen reader customers should receive equivalent information through structure, semantics and announcements.

The objective is:

Customers should be able to understand, compare and select products confidently without viewing the screen.

Product listings should communicate:

- Product identity
- Price
- Availability
- Promotions
- Ratings
- Primary actions
- in a predictable and consistent manner.


## Related Design Guide Phases

This section directly supports:

- [Phase 8: Define Product Discovery Experiences](Designing%20Audio-First%20Retail%20Experiences.md#phase-8-define-product-discovery-experiences)
- [Phase 9: Define Filter Experiences](Designing%20Audio-First%20Retail%20Experiences.md#phase-9-define-filter-experiences)
- [Phase 10: Define Sorting Experiences](Designing%20Audio-First%20Retail%20Experiences.md#phase-10-define-sorting-experiences)
- [Phase 11: Define Pagination and Result Expansion](Designing%20Audio-First%20Retail%20Experiences.md#phase-11-define-pagination-and-result-expansion)
- [Phase 13: Define Basket Behaviour](Designing%20Audio-First%20Retail%20Experiences.md#phase-13-define-basket-behaviour)

## Related Customer Journeys

This section applies to:

- Product Discovery
- Search Results
- Category Browsing
- Promotional Pages
- Product Comparison
- Recommendations
- Basket Building

## Requirement

Every product listing MUST communicate:

- Product name
- Price
- Availability
- Product position (where appropriate)
- Key product information
- Available actions
Customers MUST understand:

- What the product is
- How much it costs
- Whether it is available
- Whether it is promoted
- What actions can be taken
Product listings MUST NOT rely solely upon:

- Images
- Colour
- Badges
- Typography
- to communicate meaning.


## Rationale

Customers often make purchasing decisions directly from product listings.

Without sufficient information customers may be unable to determine:

- Product suitability
- Product availability
- Relative value
- Promotional status
- This disproportionately impacts screen reader customers if key information is communicated visually.


## Customer Goal

The customer should always understand:

- What product is being presented
- Why it may be relevant
- What it costs
- Whether it is available
- What actions are available
- without opening the product details page.


## Poor Implementation

```html
<div class="product">

    <img src="milk.jpg">

    <button>
        Add
    </button>

</div>
```
Problems:

- Product identity unclear
- Price unavailable
- Availability unknown
- Action ambiguous

## Preferred Implementation

```html
<article>

    <h3>
        <a href="/products/coop-semi-skimmed-milk">Co-op Semi-Skimmed Milk</a>
    </h3>

    <p>
        £2.40
    </p>

    <p>
        In Stock
    </p>

    <button type="button" aria-label="Add to Basket: Co-op Semi-Skimmed Milk">
        Add to Basket
    </button>

</article>
```
Benefits:

- Product identifiable
- Price available
- Availability communicated
- Action explicit

## Reference Implementation


Use a product detail link for the item name where there is a detail page. Keep the visible phrase in each accessible action name and add the product or variant as context. Use unique IDs if names reference card headings.

Standard Product Listing
```html
<article>

    <h3>
        <a href="/products/coop-semi-skimmed-milk">Co-op Semi-Skimmed Milk 2 Litres</a>
    </h3>

    <p>
        £2.40
    </p>

    <p>
        In Stock
    </p>

    <button type="button" aria-label="Add to Basket: Co-op Semi-Skimmed Milk 2 Litres">
        Add to Basket
    </button>

</article>
```
Product Position Example
Where helpful, product position MAY be communicated.

```html
<p>
    Product 1 of 24
</p>
```
Expected announcement:

Product 1 of 24.

This can improve orientation during large result sets.

Product List Example
```html
<section>

    <h2>
        Search Results
    </h2>

    <article>
        ...
    </article>

    <article>
        ...
    </article>

</section>
```
Products should be grouped logically.


## Dynamic Behaviour Example


### Customer Action

Activate:

Add to Basket


### System Behaviour

Product added.

Basket updated.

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

### Expected Outcome

Customer understands:

- Action succeeded
- Product added
- Shopping can continue

### Expected Announcement

Co-op Semi-Skimmed Milk added to basket.


## Live Region Example

Product availability may change dynamically.

HTML
```html
<div
    id="availability-status"
    role="status"
>

</div>
```
JavaScript
```js
availabilityStatus.textContent =
    'Co-op Semi-Skimmed Milk is now out of stock.';
```

### Expected Announcement

Co-op Semi-Skimmed Milk is now out of stock.

Product Pricing Standards

When the same product appears more than once, distinguish actionable variants in the visible or accessible action name while keeping the visible phrase intact. Test a page containing at least two variants by keyboard, in a screen-reader control list, and with the supported speech input.

Prices MUST be communicated clearly.

Preferred:

```html
<p>
    £2.40
</p>
```
Avoid:

```html
<span class="sale-price">
    £2.40
</span>
```
without textual context.

Promotional Pricing Example
```html
<p>
    Was £3.00
</p>
```

```html
<p>
    Now £2.40
</p>
```

```html
<p>
    Save £0.60
</p>
```
Expected announcement:

Was £3.00.

Now £2.40.

Save £0.60.

Customers should understand pricing changes.

Promotion Standards
Promotions MUST be communicated explicitly.

Example
```html
<p>
    Promotional Offer
</p>
```
Expected announcement:

Promotional Offer.

Sponsored Product Example
```html
<p>
    Sponsored Product
</p>
```
Expected announcement:

Sponsored Product.

Customers should understand why products appear prominently.

Availability Standards
Availability MUST be communicated.

Preferred:

```html
<p>
    In Stock
</p>
```
```html
<p>
    Low Stock
</p>
```
```html
<p>
    Out of Stock
</p>
```
Avoid communicating availability using colour only.

Ratings Example
```html
<p>
    Customer Rating: 4.5 out of 5 stars
</p>
```
Expected announcement:

Customer Rating: 4.5 out of 5 stars.

Product Comparison Support
Listings should expose comparable information consistently.

Example:

Product A:

- Price
- Availability
- Rating
- Promotion
Product B:

- Price
- Availability
- Rating
- Promotion
- Customers should not need to navigate different structures for different products.

Product Image Standards
Images SHOULD support shopping decisions.

However:

Critical information MUST NOT exist only within images.

Example:

Avoid:

Discount shown only in promotional banner image.
Prefer:

```html
<p>
    Save £0.60
</p>
```
Mobile Product Listing Example
Mobile product cards should provide equivalent information.

```html
<article>

    <h3>
        Co-op Semi-Skimmed Milk
    </h3>

    <p>
        £2.40
    </p>

    <button>
        Add to Basket
    </button>

</article>
```
Touch-friendly presentation should not reduce information.

Product Recommendation Example
```html
<section>

    <h2>
        Recommended Products
    </h2>

</section>
```
Expected announcement:

Recommended Products. Heading level 2.

Customers should understand why products are grouped.


## Screen Reader Experience


### Entry

Expected announcement:

Search Results. Heading level 2.


### Navigation

Expected announcement:

Co-op Semi-Skimmed Milk 2 Litres. Heading level 3.


### Interaction

Customer activates:

Add to Basket.


### Success

Expected announcement:

Co-op Semi-Skimmed Milk added to basket.


### Error

Expected announcement:

Product unavailable.


### Recovery

Expected announcement:

View similar products.


## Comparable experience across interaction modes

Visual presentation may communicate:

- Product images
- Product cards
- Pricing treatments
- Availability indicators
- Promotional badges
Screen reader customers should receive equivalent understanding through:

- Structured content
- Product headings
- Explicit pricing
- Availability messaging
- Status announcements
- The communication method differs.

The customer outcome should not.

Product Card Structure Standards
Recommended order:

Product Position (Optional)

Product Name

Price

Promotion

Availability

Rating

Primary Action
This sequence supports rapid evaluation.


## Acceptance Criteria

Pass if:

- Product name available.
- Price available.
- Availability available.
- Actions clearly labelled.
- Promotions communicated.
- Sponsored content identified.
- Dynamic changes announced.
Fail if:

- Critical information image-dependent.
- Promotions hidden.
- Availability colour-only.
- Actions unclear.

## Common Anti-Patterns

Price Communicated Through Styling Alone
Availability Communicated Through Colour Alone
Promotional Content Not Identified
Ambiguous Actions
Add
instead of:

- Add to Basket
- Image-Dependent Product Information
- Critical product details unavailable outside imagery.


## Testing Procedure


### Keyboard Test

Verify:

- Product cards reachable.
- Actions operable.
- Navigation logical.

### Screen Reader Test

Verify:

- Product names announced.
- Prices announced.
- Availability announced.
- Promotions announced.
- Actions announced.

### Mobile Screen Reader Test

Verify:

- Product structure understandable.
- Actions discoverable.
- Product information complete.

### Retail Scenario Test

Search for milk.
Review multiple products.
Compare prices.
Identify promotion.
Add product to basket.
Handle stock change.
Pass if:

- Product understanding possible without visual inspection.
- Comparison efficient.
- Actions clear.

## WCAG 2.2 Mapping

Supports:

- 1.1.1 Non-text Content
- 1.3.1 Info and Relationships
- 1.3.2 Meaningful Sequence
- 2.4.6 Headings and Labels
- 4.1.2 Name, Role, Value
- 4.1.3 Status Messages

## BBC Screen Reader UX Mapping

Supports:

- Product Discovery
- Dynamic Updates
- Content Structure
- Announced Content
- Recovery Design
- UX Improvements

## Relationship to Later Sections

This section establishes the product listing model used throughout:

- Section 14: Product Detail Standards
- Section 15: Basket Standards
- Section 16: Delivery Standards
- Section 18: Checkout Standards
- All product listing implementations MUST comply with the requirements defined in this section.
