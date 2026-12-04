# Section 25: WCAG 2.2 Mapping

For platform-specific checks on these examples, see [web, iOS and Android pattern tests](Platform_Testing.md).

## Purpose

This section provides traceability between:

- WCAG 2.2 Success Criteria
- The Audio-First Retail Experience Design Guide
- The Audio-First Retail Implementation Guide
The purpose of this mapping is to demonstrate how the standards defined throughout this guide support conformance with WCAG 2.2.

It is important to understand that:

Conformance with WCAG 2.2 does not automatically guarantee a comparable customer experience.

Similarly:

A positive customer experience should not require deviation from WCAG 2.2.

This guide treats WCAG as the minimum accessibility baseline and builds additional customer experience requirements above it.


## Related Design Guide Phases

This section applies to:

- All Design Guide Phases
- All Implementation Guide Sections

## Related Customer Journeys

This section applies to:

- Product Discovery
- Product Evaluation
- Basket Management
- Delivery Selection
- Checkout
- Payment
- Order Confirmation
- Account Management

## Requirement

Every implementation SHOULD:

- Satisfy applicable WCAG 2.2 Success Criteria.
- Demonstrate traceability to design requirements.
- Demonstrate traceability to implementation requirements.
- Support comparable customer experiences.
- WCAG compliance MUST NOT be treated as the sole measure of accessibility quality.


## Rationale

WCAG identifies accessibility requirements.

Customers experience journeys.

The relationship is:

WCAG Requirement

↓

Implementation Requirement

↓

Customer Experience

↓

Business Outcome
Traceability ensures accessibility requirements remain connected to customer outcomes.


## Customer Goal

The customer should experience:

- Equal access
- Equal understanding
- Equal confidence
- Equal control
- regardless of technology used.


## Mapping Methodology


Record the applicable WCAG version and target level for the assessed service. Identify each mapped criterion by identifier and level. Where the target is Level AA, include applicable Level A and AA criteria, and identify any Level AAA checks as additional guidance. Record scoped observations with the source criterion and test configuration, and keep an unverified mapping separate from a conformance claim. Use the [W3C WCAG 2.2 Recommendation](https://www.w3.org/TR/WCAG22/) for criterion wording and levels.

Each success criterion should be evaluated against:

Design Intent

↓

Implementation Standard

↓

Verification Method

↓


## Customer Outcome

The implementation guide acts as the implementation layer between WCAG and customer experience.

Principle 1: Perceivable
1.1 Text Alternatives
Success Criterion 1.1.1 Non-Text Content
Supports:

- Section 13 Product Listing Standards
- Section 14 Product Detail Standards
Examples:

```html
<img
    alt="Co-op Semi-Skimmed Milk 2 Litres"
>
```
Supports:

- Product understanding
- Product identification
Customer outcome:

Product information available without viewing images.

1.3 Adaptable
Success Criterion 1.3.1 Info and Relationships
Supports:

- Section 3 Semantic Architecture
- Section 4 Forms
- Section 13 Product Listings
- Section 14 Product Details
Examples:

```html
<fieldset>

<legend>

<h1>

<section>
```
Customer outcome:

Relationships are understandable through structure.

Success Criterion 1.3.2 Meaningful Sequence
Supports:

- Section 3 Semantic Architecture
- Section 17 Order Summary
- Section 18 Checkout Flow
Customer outcome:

Content remains understandable regardless of presentation.

Principle 2: Operable
2.1 Keyboard Accessible
Success Criterion 2.1.1 Keyboard
Supports:

- Section 4 Forms
- Section 7 Focus Management
- Section 15 Basket
- Section 18 Checkout
Customer outcome:

All retail journeys can be completed without a mouse.

2.2 Enough Time
Success Criterion 2.2.1 Timing Adjustable
Supports:

Section 24 Session Management
Customer outcome:

Customers can respond appropriately to time limits.

Success Criterion 2.2.6 Timeouts
Supports:

Section 24 Session Management
Examples:

Your session will expire in 5 minutes.
Customer outcome:

Customers are not surprised by session expiry.

2.4 Navigable
Success Criterion 2.4.1 Bypass Blocks
Supports:

Section 3 Semantic Architecture
Customer outcome:

Efficient page navigation.

Success Criterion 2.4.3 Focus Order
Supports:

Section 7 Focus Management
Customer outcome:

Customers remain oriented.

Success Criterion 2.4.6 Headings and Labels
Supports:

Sections 3–20
Customer outcome:

Navigation and interactions are understandable.

Success Criterion 2.4.7 Focus Visible
Supports:

Section 7 Focus Management
Customer outcome:

Current location remains discoverable.

Success Criterion 2.4.10 Section Headings
Supports:

- Section 3 Semantic Architecture
- Section 17 Order Summary
- Section 20 Order Confirmation
Customer outcome:

Information structures remain understandable.

Principle 3: Understandable
3.2 Predictable
Success Criterion 3.2.1 On Focus
Supports:

Section 7 Focus Management
Customer outcome:

Focus does not trigger unexpected behaviour.

Success Criterion 3.2.2 On Input
Supports:

- Section 5 Validation
- Section 9 Search
- Section 10 Filters
- Section 11 Sorting
Customer outcome:

Customer remains in control.

3.3 Input Assistance
Success Criterion 3.3.1 Error Identification
Supports:

- Section 5 Validation
- Section 22 Error Handling
Customer outcome:

Customers understand problems.

Success Criterion 3.3.2 Labels or Instructions
Supports:

- Section 4 Forms
- Section 6 Authentication
- Section 19 Payment
Customer outcome:

Customers understand requirements.

Success Criterion 3.3.3 Error Suggestion
Supports:

- Section 5 Validation
- Section 22 Error Handling
Customer outcome:

Recovery supported.

Success Criterion 3.3.4 Error Prevention
Supports:

- Section 17 Order Summary
- Section 18 Checkout
- Section 19 Payment
Customer outcome:

Mistakes prevented before commitment.

Success Criterion 3.3.7 Redundant Entry
Supports:

- Section 5 Validation
- Section 18 Checkout
Customer outcome:

Reduced customer effort.

Success Criterion 3.3.8 Accessible Authentication (Minimum)
Supports:

Section 6 Authentication
Customer outcome:

Authentication barriers reduced.

Success Criterion 3.3.9 Accessible Authentication (Enhanced)
Supports:

Section 6 Authentication
Customer outcome:

Authentication remains accessible without cognitive tests.

Principle 4: Robust
4.1 Compatible
Success Criterion 4.1.2 Name, Role, Value
Supports:

All interactive sections.
Examples:

```html
<button>

<input>

<select>
```
Customer outcome:

Controls behave predictably.

Success Criterion 4.1.3 Status Messages
Supports:

- Section 8 Announcements
- Section 21 Loading States
- Section 22 Error Handling
- Section 23 Retry Standards
Examples:

role="status"

role="alert"
Customer outcome:

Dynamic changes are communicated.

New WCAG 2.2 Success Criteria Coverage
2.4.11 Focus Not Obscured (Minimum)
Supports:

Section 7 Focus Management
Customer outcome:

Focus remains discoverable.

2.4.12 Focus Not Obscured (Enhanced)
Supports:

Section 7 Focus Management
Customer outcome:

Focus remains visible in complex layouts.

2.4.13 Focus Appearance
Supports:

Section 7 Focus Management
Customer outcome:

Focus indicators remain usable.

3.3.7 Redundant Entry
Supports:

- Section 18 Checkout
- Section 24 Session Management
Customer outcome:

Reduced customer effort.

3.3.8 Accessible Authentication
Supports:

Section 6 Authentication
Customer outcome:

Reduced cognitive burden.

Coverage Matrix

| Section | Primary WCAG Coverage |
| --- | --- |
| 1 Introduction | Foundational |
| 2 Implementation Principles | Foundational |
| 3 Semantic Architecture | 1.3.x, 2.4.x |
| 4 Forms | 3.3.x, 4.1.x |
| 5 Validation | 3.3.x |
| 6 Authentication | 3.3.8, 3.3.9 |
| 7 Focus Management | 2.4.x |
| 8 Announcements | 4.1.3 |
| 9 Search | 1.3.x, 4.1.x |
| 10 Filters | 1.3.x, 4.1.x |
| 11 Sorting | 1.3.x, 4.1.x |
| 12 Pagination | 2.4.x |
| 13 Product Listings | 1.1.1, 1.3.x |
| 14 Product Details | 1.1.1, 1.3.x |
| 15 Basket | 4.1.3 |
| 16 Delivery | 3.3.x |
| 17 Order Summary | 3.3.4 |
| 18 Checkout | 3.3.x |
| 19 Payment | 3.3.x, 4.1.3 |
| 20 Order Confirmation | 4.1.3 |
| 21 Loading States | 4.1.3 |
| 22 Error Handling | 3.3.x |
| 23 Retry | 3.3.x |
| 24 Session Management | 2.2.x |

Verification Standards
WCAG conformance SHOULD be verified using:

Automated Testing

↓

Manual Testing

↓

Screen Reader Testing

↓

Customer Journey Testing

↓

User Research
No single method is sufficient on its own.


## Acceptance Criteria

Pass if:

- Applicable WCAG criteria mapped.
- Traceability maintained.
- Customer outcomes identified.
- Verification approach documented.
Fail if:

- Compliance cannot be demonstrated.
- Customer outcomes disconnected from implementation.
- Traceability absent.

## Common Anti-Patterns

WCAG Checklist Mentality
Treating accessibility as a compliance exercise rather than a customer experience discipline.

Traceability Gaps
Implementation exists with no customer justification.

UI-Level Testing Only
Ignoring end-to-end customer journeys.

Automated Testing Reliance
Assuming automated testing proves accessibility.


## Testing Procedure

Standards Review
Verify:

- Every section mapped.
- Every success criterion considered.
- Implementation Review
Verify:

- WCAG coverage demonstrable.
- Customer Journey Review
Verify:

- Customer outcomes achieved.
- Research Review
Verify:

- Real customer experience validated.
- Comparable Experience Standard
- WCAG compliance is not the end goal.

The end goal is:

Comparable Understanding

Comparable Confidence

Comparable Control

Comparable Completion
for customers using screen readers and other assistive technologies.


## BBC Screen Reader UX Mapping

This section supports:

All BBC Screen Reader UX methodology stages.
It acts as the traceability bridge between:

WCAG

↓

BBC Methodology

↓

Design Guide

↓

Implementation Guide

↓

Customer Experience

## Relationship to Later Sections

This section provides the governance foundation for:

- Section 26: Screen Reader Test Scripts
- Section 27: Accessibility Acceptance Criteria
- Section 28: Research and Optimisation Requirements
- Section 29: Dark Patterns and Inclusive Experience Review
- All future verification activities SHOULD use this mapping as their reference structure.
