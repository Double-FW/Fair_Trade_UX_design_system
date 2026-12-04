# Section 3: Semantic Page Architecture

For platform-specific checks on these examples, see [web, iOS and Android pattern tests](Platform_Testing.md).

## Purpose

Semantic page architecture forms the foundation of every audio-first retail experience.

Just as visual design creates relationships through:

- Layout
- Position
- Colour
- Typography
- Spacing
semantic architecture creates relationships through:

- Landmarks
- Headings
- Regions
- Lists
- Forms
- Labels
Screen reader users frequently navigate by:

- Landmark
- Heading
- Form Field
- List
- Region
- As a result, page structure is not merely a technical concern.

Page structure is navigation.

Page structure is orientation.

Page structure is wayfinding.

Every subsequent pattern in this guide depends upon a strong semantic foundation.


## Related Design Guide Phases

This section directly supports:

- [Phase 3: Define Information Architecture](Designing%20Audio-First%20Retail%20Experiences.md#phase-3-define-information-architecture)
- [Phase 4: Define Groups](Designing%20Audio-First%20Retail%20Experiences.md#phase-4-define-groups)
- [Phase 5: Define Reading Order](Designing%20Audio-First%20Retail%20Experiences.md#phase-5-define-reading-order)
- [Phase 6: Define the Non-Visual Script](Designing%20Audio-First%20Retail%20Experiences.md#phase-6-define-the-non-visual-script)
- This section establishes the semantic framework that underpins every subsequent customer journey.


## Related Customer Journeys

This section applies to:

- Product Search
- Product Discovery
- Product Listings
- Product Details
- Basket
- Checkout
- Sign In
- Registration
- Account Management
- Order Confirmation
Any page that communicates information or supports interaction should comply with the requirements in this section.


## Requirement

Every retail page MUST expose a meaningful semantic structure that communicates:

- Page purpose
- Navigation structure
- Content hierarchy
- Task flow
- Relationships between content
At a minimum:

- One primary page heading
- Main content region
- Navigation region where appropriate
- Meaningful section headings
- Logical heading hierarchy
- Implementations MUST use semantic HTML wherever possible.


## Rationale

Sighted customers infer structure through:

- Positioning
- Layout
- Typography
- White space
- Design patterns
Screen reader customers rely upon:

- Headings
- Landmarks
- Grouping
- Regions
- Lists
Without semantic structure, customers may struggle to understand:

- Where they are
- What is available
- What they can do next

## Customer Goal

The customer should always be able to answer:

- Where am I?
- What page is this?
- What sections are available?
- What information exists?
- What should I do next?
- without visual inspection.


## Poor Implementation

Visually styled content without semantic meaning.

```html
<div class="page-title">
    Search Results
</div>
```

```html
<div class="filters">
    Product Filters
</div>
```

```html
<div class="results">
    Results
</div>
```
Problems:

- No headings
- No hierarchy
- No landmarks
- No navigation structure
- No programmatic relationships
- The customer must infer structure.

### Page shell with a bypass link

**Example maturity: standalone demonstration.** This standalone shell illustrates a skip link, a page title and a single main content area. Replace the example destinations in the host.

```html
<!doctype html>
<html lang="en-GB">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Search results | Fair Trade example</title>
  <style>
    .skip-link:not(:focus) {
      position: absolute;
      width: 1px;
      height: 1px;
      overflow: hidden;
      clip-path: inset(50%);
      white-space: nowrap;
    }
    :focus-visible { outline: 3px solid currentColor; outline-offset: 3px; }
  </style>
</head>
<body>
  <a class="skip-link" href="#main-content">Skip to main content</a>
  <header>
    <nav aria-label="Main navigation"><a href="/">Shop home</a></nav>
  </header>
  <main id="main-content" tabindex="-1">
    <h1>Search results</h1>
    <section aria-labelledby="filters-heading">
      <h2 id="filters-heading">Product filters</h2>
    </section>
    <section aria-labelledby="results-heading">
      <h2 id="results-heading">Results</h2>
    </section>
  </main>
</body>
</html>
```

Verify that the skip link is the first Tab stop, is visible when focused, and that activation takes focus to the main area with the next Tab inside it if there are controls. Reserve space for focused items when the host adds sticky checkout chrome. Check visible and unobscured focus at zoom and with forced colours. Name additional regions only where they support navigation.


## Reference Implementation

Search Results Page
```html
<body>

    <header>

        <h1>
            Search Results
        </h1>

    </header>

    <nav aria-label="Main Navigation">

        <ul>

            <li>
                <a href="/groceries">
                    Groceries
                </a>
            </li>

            <li>
                <a href="/offers">
                    Offers
                </a>
            </li>

        </ul>

    </nav>

    <main>

        <section>

            <h2>
                Product Filters
            </h2>

        </section>

        <section>

            <h2>
                Search Results
            </h2>

        </section>

        <section>

            <h2>
                Pagination
            </h2>

        </section>

    </main>

    <footer>

        Customer Support

    </footer>

</body>
```
Checkout Page
```html
<body>

    <header>

        <h1>
            Checkout
        </h1>

    </header>

    <main>

        <section>

            <h2>
                Customer Details
            </h2>

        </section>

        <section>

            <h2>
                Delivery
            </h2>

        </section>

        <section>

            <h2>
                Payment
            </h2>

        </section>

        <section>

            <h2>
                Order Summary
            </h2>

        </section>

    </main>

</body>
```

## Dynamic Behaviour Example


### Customer Action

Customer applies a filter.


### System Behaviour

Results are reduced from:

84 products

to:

18 products

The structure remains unchanged.

HTML
```html
<h2>
    Search Results
</h2>
```

```html
<p
    id="results-count"
>
    84 products found

</p>
```
JavaScript
```js
resultsCount.textContent =
    '18 products found';
```

### Expected Outcome

Customer remains oriented.

Customer understands:

- Results changed
- Page structure remains stable

### Expected Announcement

18 products found.


## Live Region Example

Customers should receive updates without losing their position.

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

Combined Outcome Example
```js
resultsStatus.textContent =
    'Brand filter applied. 18 products found.';
```
Expected announcement:

Brand filter applied. 18 products found.


## Screen Reader Experience


### Entry

Expected announcement:

Search Results. Heading level 1.


### Navigation

Expected heading sequence:

Product Filters. Heading level 2.

Search Results. Heading level 2.

Pagination. Heading level 2.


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

Visual presentation may communicate structure through:

- Layout
- Typography
- Positioning
- Visual grouping
Screen reader customers should receive equivalent understanding from:

- Headings
- Landmarks
- Regions
- Lists
- Semantic relationships
- The method differs.

The outcome should not.

Heading Structure Standards
Headings communicate hierarchy.

Preferred:

```html
<h1>
    Search Results
</h1>
```

```html
<h2>
    Product Filters
</h2>
```

```html
<h2>
    Search Results
</h2>
```

```html
<h3>
    Milk Products
</h3>
```

```html
<h3>
    Cheese Products
</h3>
```
Avoid:

```html
<h1>
    Search Results
</h1>
```

```html
<h4>
    Filters
</h4>
```
Do not skip heading levels without justification.

Landmark Standards
Retail pages SHOULD use:

```html
<header>
<nav>
<main>
<footer>
```
Additional landmarks MAY be used where customer benefit exists.

Example:

```html
<aside>
```
for a persistent basket summary.


## Acceptance Criteria

Pass if:

- Single H1 exists.
- Main region exists.
- Navigation region exists where appropriate.
- Headings follow logical hierarchy.
- Structure survives dynamic updates.
- Landmarks are available to assistive technologies.
- Content relationships are clear.
Fail if:

- Headings are visual only.
- Landmarks absent.
- Dynamic updates destroy structure.
- Content appears visually grouped but lacks semantic relationships.

## Common Anti-Patterns

Visual Heading Only
```html
<div style="font-size: 40px">
    Search Results
</div>
```
Multiple Unrelated H1 Elements
```html
<h1>
    Filters
</h1>
```

```html
<h1>
    Results
</h1>
```

```html
<h1>
    Basket
</h1>
```
Landmarkless Pages
```html
<div>
    Entire Page
</div>
```
Heading Level Skips
```html
<h1>
```
followed by:

```html
<h4>
```
Structural Page Replacement
Replacing entire page architecture when results update.


## Testing Procedure


### Keyboard Test

Verify:

- Headings reachable.
- Landmarks reachable.
- Reading order logical.

### Screen Reader Test

Verify:

- H1 announced.
- Heading hierarchy available.
- Landmarks available.
- Dynamic updates communicated.

### Mobile Screen Reader Test

Verify:

- Heading hierarchy remains understandable.
- Landmarks discoverable.
- Structure remains stable during updates.

### Retail Scenario Test

Search for a product.
Apply a filter.
Change sort order.
Navigate by headings.
Navigate by landmarks.
Pass if:

- Customer remains oriented.
- Structure remains understandable.
- Dynamic changes do not disrupt navigation.

## WCAG 2.2 Mapping

Supports:

- 1.3.1 Info and Relationships
- 1.3.2 Meaningful Sequence
- 2.4.1 Bypass Blocks
- 2.4.6 Headings and Labels
- 2.4.10 Section Headings
- 4.1.2 Name, Role, Value

## BBC Screen Reader UX Mapping

Supports:

- Content Order
- Semantic Structure
- Navigation Strategy
- Announced Content
- Dynamic Updates
- Focus Behaviour

## Relationship to Later Sections

This section establishes the semantic foundation used throughout:

- Section 4: Form Architecture Standards
- Section 5: Validation Standards
- Section 6: Authentication Standards
- Section 9: Search Standards
- Section 10: Filter Standards
- Section 13: Product Listing Standards
- Section 20: Order Confirmation Standards
All subsequent patterns assume that the requirements defined within this section have already been implemented.
