# Section 14: Product Detail Standards

For platform-specific checks on these examples, see [web, iOS and Android pattern tests](Platform_Testing.md).

## Purpose

Product detail pages allow customers to evaluate a product in sufficient detail to make a purchasing decision.

Where product listings support product discovery, product detail pages support product evaluation.

Customers use product detail pages to understand:

- Product identity
- Product features
- Product specifications
- Product pricing
- Product availability
- Delivery options
- Variants
- Reviews
- Promotions
- Purchasing options
For sighted customers these decisions are often supported through:

- Product imagery
- Feature panels
- Visual pricing treatments
- Promotional badges
- Specification tables
- Customer review summaries
- Screen reader customers should receive equivalent information and confidence.

The objective is:

Customers should be able to evaluate, compare and purchase products confidently without viewing the screen.


## Related Design Guide Phases

This section directly supports:

- [Phase 8: Define Product Discovery Experiences](Designing%20Audio-First%20Retail%20Experiences.md#phase-8-define-product-discovery-experiences)
- [Phase 13: Define Basket Behaviour](Designing%20Audio-First%20Retail%20Experiences.md#phase-13-define-basket-behaviour)
- [Phase 18: Define Checkout Experiences](Designing%20Audio-First%20Retail%20Experiences.md#phase-18-define-checkout-experiences)
- [Phase 22: Define Order Confirmation](Designing%20Audio-First%20Retail%20Experiences.md#phase-22-define-order-confirmation)

## Related Customer Journeys

This section applies to:

- Product Evaluation
- Product Comparison
- Basket Building
- Product Configuration
- Delivery Decisions
- Purchase Decisions

## Requirement

Every product detail page MUST communicate:

- Product name
- Price
- Availability
- Product description
- Product specifications
- Delivery information
- Available variants
- Reviews and ratings
- Primary actions
Customers MUST understand:

- What the product is
- Whether it meets their needs
- Whether it can be purchased
- How much it costs
- How long delivery may take
- without relying on visual content alone.


## Rationale

Product detail pages often contain the information customers require to commit to a purchase.

If product information is poorly structured:

- Products become difficult to evaluate
- Comparisons become difficult
- Confidence decreases
- Basket abandonment increases
- Customers should be able to efficiently locate decision-making information.


## Customer Goal

The customer should always understand:

- What product is being viewed
- What it costs
- Whether it is available
- What options exist
- What happens if they purchase it
- without needing to interpret images.


## Poor Implementation

```html
<div class="product-page">

    <img src="milk.jpg">

    <button>
        Buy
    </button>

</div>
```
Problems:

- Product name missing
- Price missing
- Availability missing
- Action unclear
- Product information inaccessible

## Preferred Implementation

```html
<main>

    <h1>
        Co-op Semi-Skimmed Milk 2 Litres
    </h1>

    <p>
        £2.40
    </p>

    <p>
        In Stock
    </p>

    <button>
        Add to Basket
    </button>

</main>
```
Benefits:

- Product identifiable
- Price explicit
- Availability explicit
- Action clear

## Reference Implementation

Core Product Structure
```html
<main>

    <h1>
        Co-op Semi-Skimmed Milk 2 Litres
    </h1>

    <p>
        £2.40
    </p>

    <p>
        In Stock
    </p>

    <button>
        Add to Basket
    </button>

</main>
```
Product Description
```html
<section>

    <h2>
        Product Description
    </h2>

    <p>
        Semi-skimmed milk sourced from British farms.
    </p>

</section>
```
Expected announcement:

Product Description. Heading level 2.

Product Specifications
```html
<section>

    <h2>
        Product Information
    </h2>

    <dl>

        <dt>
            Volume
        </dt>

        <dd>
            2 Litres
        </dd>

        <dt>
            Storage
        </dt>

        <dd>
            Keep Refrigerated
        </dd>

    </dl>

</section>
```
This structure exposes product characteristics programmatically.

Variant Selection Standards

Carry the selected product and variant, quantity and displayed price into the basket request. If the variant changes, update its availability and price before the customer can add it. Confirm the actual line item accepted by the basket.

Customers should understand available product options.

Size Selector
```html
<fieldset>

    <legend>
        Select Size
    </legend>

    <input
        type="radio"
        id="size-1l"
        name="size"
        value="1l"
    >

    <label for="size-1l">
        1 Litre
    </label>

    <input
        type="radio"
        id="size-2l"
        name="size"
        value="2l"
    >

    <label for="size-2l">
        2 Litres
    </label>

</fieldset>
```
Expected announcement:

Select Size. Group.

1 Litre. Radio button.

2 Litres. Radio button.

Colour Selection Example
```html
<fieldset>

    <legend>
        Colour
    </legend>

    <input
        type="radio"
        id="blue"
        name="colour"
        value="blue"
    >

    <label for="blue">
        Blue
    </label>

</fieldset>
```
Colour names MUST be available as text.

Quantity Selection Standards
Customers should understand quantity changes.

HTML
```html
<label for="quantity">
    Quantity
</label>
```

```html
<input
    id="quantity"
    type="number"
    min="1"
    value="1"
>
```
Expected announcement:

Quantity. Spin button. 1.


## Dynamic Behaviour Example


### Customer Action

Customer changes quantity.


### System Behaviour

Quantity increases.

Price updates.

HTML
```html
<div
    id="quantity-status"
    role="status"
>

</div>
```
JavaScript
```js
quantityStatus.textContent =
    'Quantity updated to 3.';
```

### Expected Outcome

Customer understands:

- Quantity changed
- Product quantity increased
- Basket value may change

### Expected Announcement

Quantity updated to 3.


## Live Region Example

Variant Selection
Customer selects:

2 Litres

JavaScript
```js
productStatus.textContent =
    '2 Litre option selected.';
```

### Expected Announcement

2 Litre option selected.

Availability Change
```js
productStatus.textContent =
    'Product now out of stock.';
```
Expected announcement:

Product now out of stock.

### Product images

Provide text equivalents for meaningful details people need to compare or select a product. If an adjacent description already expresses all the useful information and the adjacent image repeats it, use empty alt on the non-interactive image. Keep the accessible name of an image-only link or button meaningful.

```html
<img src="walking-shoe-sole.jpg" alt="Deep tread with widely spaced grooves">
```

Use an example description that matches the actual image. Show crucial details, such as variant or special features, in structured product text as well. Test the product decision with images unavailable and with the supported screen-reader configuration.

Pricing Standards
Customers MUST understand:

- Current price
- Previous price
- Savings amount
- where relevant.

Promotion Example
```html
<section>

    <h2>
        Offer
    </h2>

    <p>
        Was £3.00
    </p>

    <p>
        Now £2.40
    </p>

    <p>
        Save £0.60
    </p>

</section>
```
Expected announcement:

Was £3.00.

Now £2.40.

Save £0.60.

Delivery Information Standards
Customers frequently make purchasing decisions based on delivery expectations.

HTML
```html
<section>

    <h2>
        Delivery Information
    </h2>

    <p>
        Available for next day delivery.
    </p>

</section>
```
Expected announcement:

Available for next day delivery.

Customer Rating Standards
Ratings should be communicated clearly.

HTML
```html
<section>

    <h2>
        Customer Ratings
    </h2>

    <p>
        4.5 out of 5 stars from 120 reviews.
    </p>

</section>
```
Expected announcement:

4.5 out of 5 stars from 120 reviews.

Review Standards
Reviews should be structured.

HTML
```html
<article>

    <h3>
        Excellent Product
    </h3>

    <p>
        Five stars.
    </p>

    <p>
        Great value and quality.
    </p>

</article>
```
This supports efficient review navigation.

Recommendation Standards
Related products should be clearly identified.

HTML
```html
<section>

    <h2>
        Customers Also Bought
    </h2>

</section>
```
Expected announcement:

Customers Also Bought. Heading level 2.

Add to Basket Example
```html
<button>
    Add to Basket
</button>
```
Preferred:

Add to Basket
rather than:

- Add
- The action should be explicit.

Add to Basket Dynamic Update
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
Expected announcement:

Co-op Semi-Skimmed Milk added to basket.


## Screen Reader Experience


### Entry

Expected announcement:

Co-op Semi-Skimmed Milk 2 Litres. Heading level 1.


### Navigation

Expected announcement:

Product Description. Heading level 2.

Product Information. Heading level 2.

Customer Ratings. Heading level 2.


### Interaction

Customer selects:

2 Litre. Radio button.


### Success

Expected announcement:

Product added to basket.


### Error

Expected announcement:

Product unavailable.


### Recovery

Expected announcement:

View similar products.


## Comparable experience across interaction modes

Visual presentation may help customers evaluate:

- Images
- Prices
- Ratings
- Reviews
- Promotions
- Delivery options
Screen reader customers should receive equivalent information through:

- Semantic structure
- Product specifications
- Ratings
- Announcements
- Explicit pricing
- The communication method differs.

The customer outcome should not.

Product Page Structure Standards
Recommended order:

Product Name

Price

Availability

Primary Action

Description

Specifications

Delivery Information

Ratings

Reviews

Recommendations
This order supports decision-making.


## Acceptance Criteria

Pass if:

- Product name available.
- Price available.
- Availability available.
- Variants accessible.
- Quantity selector accessible.
- Ratings understandable.
- Reviews structured.
- Delivery information available.
- Add-to-basket state communicated.
Fail if:

- Information depends solely on images.
- Variants inaccessible.
- Stock information unavailable.
- Actions unclear.

## Common Anti-Patterns

Product Information Hidden In Images
Colour-Only Variant Identification
Image-Only Promotions
Ambiguous Purchase Actions
Buy
instead of:

- Add to Basket
- Missing Delivery Information

## Testing Procedure


### Keyboard Test

Verify:

- Variants selectable.
- Quantity editable.
- Basket actions reachable.

### Screen Reader Test

Verify:

- Product identity announced.
- Pricing announced.
- Reviews accessible.
- Ratings available.
- Delivery information accessible.

### Mobile Screen Reader Test

Verify:

- Product information discoverable.
- Variants accessible.
- Basket actions usable.

### Retail Scenario Test

Open product page.
Read description.
Review specifications.
Select variant.
Change quantity.
Review delivery information.
Add product to basket.
Pass if:

- Product evaluation possible without sight.
- Product purchase possible without assistance.

## WCAG 2.2 Mapping

Supports:

- 1.1.1 Non-text Content
- 1.3.1 Info and Relationships
- 1.3.2 Meaningful Sequence
- 2.4.6 Headings and Labels
- 3.3.2 Labels or Instructions
- 4.1.2 Name, Role, Value
- 4.1.3 Status Messages

## BBC Screen Reader UX Mapping

Supports:

- Product Discovery
- Product Evaluation
- Announced Content
- Dynamic Updates
- State Changes
- Recovery Design

## Relationship to Later Sections

This section establishes the product detail model used throughout:

- Section 15: Basket Standards
- Section 16: Delivery Standards
- Section 17: Order Summary Standards
- Section 18: Checkout Flow Standards
- All product detail implementations MUST comply with the requirements defined in this section.
