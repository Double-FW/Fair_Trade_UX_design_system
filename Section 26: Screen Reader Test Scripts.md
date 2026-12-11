# Section 26: Screen Reader Test Scripts

Use the [platform-specific pattern and component tests](Platform_Testing.md) alongside these journey scripts. Record separate results for desktop web, iOS web, Android web and each supported native app.

## Purpose

This section defines the formal testing procedures used to verify that retail experiences support comparable outcomes for screen reader users.

While previous sections describe:

Requirements

Design Intent

Implementation Standards
this section defines:

Verification

Validation

Evidence Collection
The objective is:

Demonstrate that screen reader customers can successfully complete retail journeys independently, efficiently and confidently.

This section is intentionally task-oriented.

The goal is not merely to confirm technical accessibility.

The goal is to verify successful customer outcomes.


## Related Design Guide Phases

This section supports:

- All Design Guide Phases
- All Implementation Guide Sections

## Related Customer Journeys

This section applies to:

- Product Search
- Product Discovery
- Product Evaluation
- Basket Management
- Delivery Selection
- Checkout
- Payment
- Order Confirmation
- Account Management
- Customer Support

## Requirement

Screen reader testing MUST verify:

- Understanding
- Completion

### Recovery

Confidence
Control
Testing MUST NOT be limited to:

- Automated testing
- Code inspection
- WCAG conformance review
- Testing MUST assess complete customer journeys.


## Rationale

A page can pass WCAG checks while still providing a poor customer experience.

Examples include:

- Excessive verbosity
- Poor announcements
- Confusing focus behaviour
- Difficult recovery journeys
- Unusable checkout experiences
- Customer journey testing is required.


## Customer Goal

The customer should be able to:

- Discover products
- Evaluate products
- Make selections
- Complete purchases
- Recover from problems
- without assistance.

Supported Screen Readers
The minimum recommended screen reader matrix is:

| Platform | Screen Reader |
| --- | --- |
| Windows | NVDA |
| Windows | JAWS |
| macOS | VoiceOver |
| iOS | VoiceOver |
| Android | TalkBack |

### Release checks and extended coverage

Agree the supported operating system, browser, input and assistive technology combinations for the service. Record the versions and the journeys covered in each configuration. As a starting point for release checks, exercise the affected critical journeys and recovery paths with keyboard, a supported desktop screen reader such as NVDA and a supported mobile screen reader such as VoiceOver on iOS. Extend the suite based on risk, supported configurations and actual usage, including TalkBack on Android where supported. Record gaps and their consequences.

Test Evidence Requirements

Use the [POUR+S interaction acceptance matrix](POURS-interaction-acceptance.md) to identify the applicable interaction families and variants. Record the matrix row ID alongside the scenario. Evaluate satisfactory outcomes separately with suitable customer research, and mark unavailable observations as pending or blocked.

Record each test using the fields below. Keep the actual observation separate from the expected result.

| Record | Required detail |
|---|---|
| Scenario and basis | Scenario ID, journey, variant, state, source section, applicability and expected outcome |
| Build and environment | Build or fixture, device and operating system, browser, input method, assistive technology and versions |
| Observation | What happened, status, evidence reference and affected customer outcome |
| Finding and follow-up | Defect reference where applicable, severity, owner and retest status |

Use `pass`, `fail`, `blocked`, `cannot_tell`, `not_tested`, `not_applicable` or `tool_error` as defined in the [QA matrix](Fair_Trade_Outcome_Led_QA_Matrix.md#interpretation-and-traceability). Historical “not run” maps to `not_tested`; “not applicable” maps to `not_applicable`. Record the reason, scope and owner for gaps. See [the evidence framework](Section%2034%3A%20Evidence%2C%20Audit%20and%20Assurance%20Framework.md) for handling test records.
Evidence MAY include:

- Video recordings
- Audio recordings
- Screen recordings
- Observation notes
- Research findings
- Severity Model
- Critical
- Customer cannot complete task.

Examples:

- Cannot complete payment
- Cannot complete sign-in
- Cannot place order
- High
- Task completion possible but significantly impaired.

Examples:

- Major confusion
- Significant workarounds
- Recovery difficult
- Medium
- Task completion achievable with manageable impact.

Low
Minor usability issue.

Test Script 1: Product Search
Objective
Verify customers can find products.

Preconditions
Customer is on homepage.

Screen reader active.

Scenario
Locate search field.
Enter search term.
Submit search.
Review results.
Expected Outcomes
Customer understands:

- Search purpose
- Search execution
- Result count
- Product results
- Success Criteria
Pass if:

- Search field discoverable.
- Search executable.
- Results understandable.
- Result count announced.
- Test Script 2: Product Discovery
- Objective
- Verify browsing and exploration.

Scenario
Search for milk.
Apply availability filter.
Apply brand filter.
Sort by price.
Navigate multiple products.
Expected Outcomes
Customer understands:

- Active filters
- Sort order
- Product differences
- Success Criteria
Pass if:

- Filtering understandable.
- Sorting understandable.
- Product navigation efficient.
- Test Script 3: Product Evaluation
- Objective
- Verify product assessment.

Scenario
Open product page.
Review description.
Review specifications.
Review ratings.
Review delivery information.
Expected Outcomes
Customer can determine:

- Product suitability
- Availability
- Price
- Delivery expectations
- Success Criteria
Pass if:

- Product understanding possible.
- Product comparison possible.
- Purchase confidence established.
- Test Script 4: Add to Basket
- Objective
- Verify product selection.

Scenario
Add product to basket.
Confirm addition.
Open basket.
Expected Outcomes
Customer understands:

- Product added
- Basket updated
- Basket value changed
- Success Criteria
Pass if:

- Success announced.
- Basket state updated.
- Customer remains oriented.
- Test Script 5: Basket Management
- Objective
- Verify basket control.

Scenario
Change product quantity.
Remove product.
Apply promotion code.
Review totals.
Expected Outcomes
Customer understands:

- Basket contents
- Basket changes
- Promotional impact
- Success Criteria
Pass if:

- Quantity updates communicated.
- Total updates communicated.
- Promotions understandable.
- Test Script 6: Delivery Selection
- Objective
- Verify delivery decision-making.

Scenario
Open delivery options.
Compare methods.
Select slot.
Review delivery summary.
Expected Outcomes
Customer understands:

- Delivery costs
- Delivery timing
- Delivery selection
- Success Criteria
Pass if:

- Delivery options understandable.
- Delivery implications clear.
- Test Script 7: Checkout
- Objective
- Verify checkout progression.

Scenario
Enter customer details.
Complete delivery step.
Complete payment step.
Review order.
Expected Outcomes
Customer understands:

- Progress
- Remaining steps
- Completion requirements
- Success Criteria
Pass if:

- Progress understandable.
- Navigation predictable.
- Recovery available.
- Test Script 8: Payment
- Objective
- Verify payment completion.

Scenario
Select payment method.
Enter details.
Submit payment.
Complete any verification.
Expected Outcomes
Customer understands:

- Payment amount
- Processing state
- Payment outcome
- Success Criteria
Pass if:

- Payment possible independently.
- Processing communicated.
- Success communicated.
- Test Script 9: Payment Failure Recovery
- Objective
- Verify recovery from payment failure.

Scenario
Exercise two separate outcomes in a test environment. For a confirmed decline with an eligible retry, check the explanation and alternative method. For a timeout with an unknown outcome, check that the customer can retrieve the existing attempt status and reach support without starting a new payment. Repeat after refresh or return from the provider, and check for duplicate orders or payments.
Expected Outcomes
Customer understands:

- Failure reason
- Available recovery
- Success Criteria
Pass if:

Recovery is achievable in each state. A pending or unknown attempt does not trigger a new payment, and its eventual result can be checked.
Test Script 10: Order Confirmation

Include a guest variant. Close confirmation, retrieve the order through the guest route and verify access to tracking and after-sales support. Extend the check to starting a return, obtaining return instructions and finding the refund or complaint route using [Customer Communications and Complaints Standards](Section%2032%3A%20Customer%20Communications%20and%20Complaints%20Standards.md).

Objective
Verify completion experience.

Scenario
Complete purchase.
Review confirmation.
Review order number.
Locate tracking information.
Expected Outcomes
Customer understands:

- Order succeeded
- Order reference
- Next steps
- Success Criteria
Pass if:

- Confirmation understandable.
- Tracking discoverable.
- Test Script 11: Validation And Error Recovery
- Objective
- Verify recovery from mistakes.

Scenario
Submit invalid email.
Submit invalid postcode.
Trigger multiple validation errors.
Expected Outcomes
Customer understands:

- What failed
- How to fix it
- Success Criteria
Pass if:

- Errors announced.
- Recovery explanations provided.
- Test Script 12: Session Management
- Objective
- Verify session handling.

Scenario
Trigger timeout warning.
Extend session.
Trigger session expiry.
Recover session.
Expected Outcomes
Customer understands:

- Session status
- Recovery path
- Success Criteria
Pass if:

- Warnings understandable.
- Recovery achievable.
- Mobile Screen Reader Protocol
Select the applicable mobile journey scripts for supported VoiceOver on iOS and TalkBack on Android configurations. Record configurations exercised, deviations and coverage gaps.
Additional checks:

- Touch exploration
- Rotor navigation
- Gesture navigation
- Virtual keyboard interactions
- Comparative Experience Assessment
After each test, testers SHOULD answer:

Could the task be completed?

Was the journey understandable?

Was the experience efficient?

Was confidence maintained?

Would the customer trust the outcome?
These questions guide the tester’s observations and hypotheses for the defined scenario. They do not establish what customers feel or prove a comparable experience for everyone. Assess understanding, effort, confidence, choice and satisfaction through appropriate participant research, record differing accounts and limitations, and keep those findings distinct from expert checks.

Evidence Template
For each test record:

Journey Name

Screen Reader

Browser

Device

Result status using the QA matrix vocabulary

Findings

Severity

Recommended Fix

Retest Result

## Acceptance Criteria

Pass if:

- All critical journeys pass.
- Independent completion possible.
- Recovery achievable.
- Comparable experience assessed for the stated scope, with appropriate participant evidence and limitations recorded.
Fail if:

- Task completion blocked.
- Recovery unavailable.
- Critical information inaccessible.

## Common Anti-Patterns

Navigation-Only Testing
Testing headings but not customer journeys.

Announcement-Only Testing
Ignoring outcome quality.

Single Screen Reader Testing
Assuming all screen readers behave identically.

Checkout Not Tested
Focusing exclusively on product pages.

Accessibility Without Usability
Technically compliant but practically difficult.

Test Programme Structure
Recommended execution order:

1 Search

2 Discovery

3 Product Evaluation

4 Basket

5 Delivery

6 Checkout

7 Payment

8 Confirmation

9 Error Recovery

10 Session Management
This sequence mirrors the retail customer journey.

Success Definition
The objective of testing is not:

No Accessibility Defects
The objective is:

Comparable Understanding

Comparable Confidence

Comparable Control

Comparable Completion
for customers using screen readers.


## BBC Screen Reader UX Mapping

This section serves as the operational verification framework for:

- Content Order
- Navigation Structure
- Announced Content
- Dynamic Updates
- Recovery Design
- Focus Behaviour
- Customer Confidence

## Relationship to Later Sections

This section establishes the testing methodology used throughout:

- Section 27: Accessibility Acceptance Criteria
- Section 28: Research and Optimisation Requirements
- Section 30: EN 301 549 Mapping
- Section 31: EAA Annex I Mapping
- All conformance claims SHOULD be supported by evidence gathered using these test scripts.
