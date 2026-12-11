# Section 1: Introduction

For platform-specific checks on these examples, see [web, iOS and Android pattern tests](Platform_Testing.md).

## Purpose

This guide provides implementation standards, reference patterns and verification requirements for building audio-first retail experiences that deliver a customer experience comparable to that of a sighted customer.

The guide accompanies the Audio-First Retail Experience Design Guide.

Where the Design Guide answers:

What should the customer experience be?

This Implementation Guide answers:

How should teams implement, test and maintain that experience?

This document provides:

- Implementation standards
- Reference implementations
- Semantic HTML patterns
- Vanilla JavaScript examples
- Dynamic update patterns
- Live region patterns
- Screen reader expectations
- Testing procedures
- Acceptance criteria
The objective is not simply accessibility compliance.

The objective is:

A screen reader customer should receive information, context, confidence and control comparable to that available to a sighted customer.


## Related Design Guide Phases

This section supports all phases of the Audio-First Retail Experience Design Guide.

In particular:

- [Phase 1: Define the Shopper Goal](Designing%20Audio-First%20Retail%20Experiences.md#phase-1-define-the-shopper-goal)
- [Phase 2: Define the Customer Narrative](Designing%20Audio-First%20Retail%20Experiences.md#phase-2-define-the-customer-narrative)
- [Phase 3: Define Information Architecture](Designing%20Audio-First%20Retail%20Experiences.md#phase-3-define-information-architecture)
- [Phase 21: Define Dynamic Announcements](Designing%20Audio-First%20Retail%20Experiences.md#phase-21-define-dynamic-announcements)
- [Phase 23: Review for Dark and Deceptive Patterns](Designing%20Audio-First%20Retail%20Experiences.md#phase-23-review-for-dark-and-deceptive-patterns)
- [Phase 24: Research and Optimisation Framework](Designing%20Audio-First%20Retail%20Experiences.md#phase-24-research-and-optimisation-framework)
This section provides the implementation foundations used throughout the remainder of the guide.


## Related Customer Journeys

This section applies to all retail journeys, including:

- Product Search
- Product Discovery
- Product Comparison
- Basket Management
- Checkout
- Authentication
- Account Management
- Delivery Selection
- Payment
- Order Confirmation

## Requirement

Implementations MUST support a comparable customer experience for screen reader users.

Customers MUST be able to:

- Understand where they are
- Understand what is happening
- Understand available choices
- Recover from errors
- Complete key tasks independently
without relying on sighted assistance.


## Rationale

Visual customers often gain understanding through:

- Layout
- Position
- Colour
- Typography
- Animation
- Visual feedback
Screen reader users receive information through:

- Semantics
- Structure
- Reading order
- Announcements
- Focus behaviour
- Dynamic updates
Implementations should ensure these communication channels provide equivalent understanding.


## Customer Goal

The customer should always be able to answer:

- Where am I?
- What is this page?
- What can I do here?
- What changed?
- What happens next?
without seeing the screen.


## Poor Implementation

Visually styled content with limited semantic meaning.

```html
<div class="title">
    Search Products
</div>
```

<div class="search">
    <input type="text">
</div>

<div class="section">
    Search Results
</div>
Problems:

- No page heading
- No form label
- No structural hierarchy
- No navigation landmarks
Screen readers may provide very limited context.


## Preferred Implementation

```html
<main>

    <h1>Search Products</h1>

    <label for="search">
        Search products
    </label>

    <input
        id="search"
        type="search"
    >

    <section>

        <h2>
            Search Results
        </h2>

        <p>
            24 products found
        </p>

    </section>

</main>
```
Benefits:

- Clear heading structure
- Explicit field identification
- Section hierarchy
- Improved navigation

## Reference Implementation

Semantic Retail Page
```html
<body>

    <header>

        <h1>
            Co-op Groceries
        </h1>

    </header>

    <nav>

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

        <h2>
            Semi-Skimmed Milk
        </h2>

    </main>

    <footer>
        Customer Support
    </footer>

</body>
```
This structure supports:

- Heading navigation
- Landmark navigation
- Region navigation
- Customer orientation
without additional complexity.


## Native HTML First

Native HTML should always be the starting point.

Recommended
```html
<button>
    Add to Basket
</button>
<label for="email">Email address</label>
<input id="email" name="email" type="email">
<label for="delivery-method">Delivery method</label>
<select id="delivery-method" name="delivery-method">
    <option value="standard">Standard Delivery</option>
</select>
<fieldset>
    <legend>Delivery updates</legend>
    <input id="delivery-updates" name="delivery-updates" type="checkbox" value="yes">
    <label for="delivery-updates">Send delivery updates</label>
</fieldset>
```
Avoid Where Possible
```html
<div
    role="button"
    tabindex="0"
>
    Add to Basket
</div>
```
Custom controls create additional complexity and accessibility risk.


## Dynamic Behaviour Example

Customer Action
The customer adds an item to the basket.

System Behaviour
The basket value changes.

The customer should receive confirmation.

HTML
```html
<div id="basket-status">

    Basket total:
    £24.50

</div>
```
JavaScript
```js
const basketSummary =
    document.getElementById(
        'basket-status'
    );

basketSummary.textContent =
    'Basket total: £27.40';
```
Expected Outcome
The customer understands:

- Item added successfully
- Basket total changed
- Shopping can continue confidently
Expected Announcement
Basket total updated to £27.40.


## Live Region Example

Customers should receive meaningful updates without losing context.

HTML
```html
<div
    id="basket-live"
    role="status"
>
</div>
```
JavaScript
```js
const basketLive =
    document.getElementById(
        'basket-live'
    );

basketLive.textContent =
    'Item added to basket.';
```
Expected Announcement
Item added to basket.


## Screen Reader Experience

Entry
Customer enters page.

Expected announcement:

Search Products. Heading level 1.

Navigation
Customer navigates to search.

Expected announcement:

Search products. Search box.

Interaction
Customer performs search.

Expected announcement:

Searching products.

Success
Expected announcement:

24 products found.

Error
Expected announcement:

Search unavailable.

Recovery
Expected announcement:

Try searching again.


## Comparable experience across interaction modes

Visual presentation may communicate information through:

Layout
Positioning
Colour
Visual state changes
Screen reader customers should receive equivalent information through:

Semantics
Announcements
Structure
Reading order
Dynamic updates
The communication mechanism may differ.

The customer outcome should not.


## Acceptance Criteria

Pass if:

Page purpose is identifiable.
Controls are labelled.
Structure is semantic.
Dynamic updates can be communicated.
Customers remain oriented.
Native HTML used where practical.
Fail if:

Structure is visual only.
Controls lack labels.
Updates are silent.
Important information is unavailable to assistive technologies.

## Common Anti-Patterns

Clickable Divs
```html
<div
    role="button"
>
    Add to Basket
</div>
```
Placeholder-as-Label
```html
<input
    placeholder="Email"
>
```
Visual-Only Status
```html
<span class="success-icon">
    ✓
</span>
```
without textual confirmation.

Silent Dynamic Updates
Results, basket values or availability changing without customer notification.


## Testing Procedure

Keyboard Test
Verify:

All controls reachable.
Navigation logical.
Interactions possible without a mouse.
Screen Reader Test
Verify:

Headings announced.
Labels announced.
Dynamic updates communicated.
Customer orientation maintained.
Mobile Screen Reader Test
Verify:

Structure remains understandable.
Dynamic updates remain available.
Navigation remains predictable.
Retail Scenario Test
Search for a product.
Add a product to basket.
Observe basket update.
Change quantity.
Verify customer awareness.
Pass if:

Customer understands every major state change.
Updates are communicated.
Context remains stable.

## WCAG 2.2 Mapping

Supports:

1.3.1 Info and Relationships
2.4.1 Bypass Blocks
2.4.6 Headings and Labels
3.3.2 Labels or Instructions
4.1.2 Name, Role, Value

## BBC Screen Reader UX Mapping

Supports:

Content Order
Navigation Structure
Announced Content
Dynamic Updates
UX Improvements
Focus Behaviour

## Relationship to Later Sections

This section establishes the implementation foundations used throughout:

Section 2: Implementation Principles
Section 3: Semantic Page Architecture
Section 4: Form Architecture Standards
Section 5: Validation Standards
Section 6: Authentication Standards
Section 8: Announcement and Live Region Standards
All subsequent guidance assumes that the principles established in this section have been implemented.
