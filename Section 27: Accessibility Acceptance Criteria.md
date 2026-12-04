# Section 27: Accessibility Acceptance Criteria

## Purpose

This section defines the formal acceptance criteria used to determine whether a retail experience is suitable for release.

The purpose of acceptance criteria is to ensure that accessibility quality is evaluated consistently across:

- Products
- Features
- Enhancements
- Defect fixes
- Technology migrations
- Platform upgrades
This section establishes:

Release Readiness

Accessibility Sign-Off

Risk Evaluation

Exception Management
The objective is:

No feature should be released unless there is sufficient evidence that customers with disabilities can successfully complete the relevant journeys.


## Related Design Guide Phases

This section applies to:

- All Design Phases
- All Implementation Sections
- All Verification Activities

## Related Customer Journeys

This section applies to:

- Product Discovery
- Product Evaluation
- Basket Management
- Delivery Selection
- Checkout
- Payment
- Order Confirmation
- Customer Support

## Requirement

Accessibility acceptance MUST be based upon:

- Customer outcomes
- WCAG conformance
- Screen reader testing
- Keyboard testing
- Recovery testing
- Accessibility risk assessment
Acceptance MUST NOT rely solely upon:

- Automated testing
- Developer verification
- Visual inspection
- Accessibility acceptance should reflect the complete customer journey.


## Rationale

Accessibility defects often emerge only when:

- Multiple components interact
- Customer journeys span multiple pages
- Dynamic behaviour occurs
- Recovery journeys are attempted
- Passing individual component tests does not guarantee a successful customer experience.


## Customer Goal

The customer should be able to:

- Understand
- Navigate
- Interact
- Recover
- Complete tasks
- without requiring assistance.

Acceptance decisions should reflect these outcomes.

Acceptance Framework
Every feature should pass evaluation across five dimensions:

Compliance

↓

Functionality

↓

Usability

↓


### Recovery


↓

Comparable Experience
Failure in any critical area should prevent release.

Accessibility Acceptance Categories
Category A: Compliance
Verify conformance with:

- WCAG 2.2
- Organisational standards
- Applicable legal requirements
Evidence sources:

- Manual testing
- Automated testing
- Expert review
- Category B: Functional Accessibility
Verify that customers can:

- Access content
- Operate controls
- Complete tasks
Examples:

Search Products

Add To Basket

Proceed To Checkout

Complete Payment
Category C: Usability
Verify that experiences remain:

- Understandable
- Predictable
- Efficient
- The objective is not merely task completion.

The objective is practical task completion.

Category D: Recovery
Verify that customers can recover from:

- Errors
- Validation failures
- Session expiry
- Payment failures
- without assistance.

Category E: Comparable Experience
Verify that a customer using assistive technologies receives:

Comparable Understanding

Comparable Confidence

Comparable Control

Comparable Completion
across relevant supported ways of interacting. Assess confidence and comparable quality with suitable participant research; record the comparison, scope and limitations.

### Release decision model

| Release decision | Basis |
|---|---|
| Approved | Applicable release requirements are met and supported by evidence for the release build and scope. |
| Approved with a time-limited exception | A named authorised owner has assessed a non-blocking issue, recorded impact and scope, agreed a mitigation and assigned a remediation owner, expiry and retest date. |
| Blocked | A hard blocker remains, or essential evidence for the release decision is missing. |

Record test outcomes separately from the release decision and any standards assessment. A passing individual test does not establish a release decision. The [governance exception process](Section%2037%3A%20Accessibility%20Governance%20Operating%20Model.md) uses the critical failure and risk acceptance rules below.

Critical Failure Criteria

Assess independent access and the listed critical tasks in the declared scope. Distinguish assistance a person chooses from assistance forced by a barrier. A participant choosing assistance is not, by itself, evidence that the journey is inaccessible; investigate whether independent operation is available and whether the person can choose their preferred route. The release gate below remains in force. Record the evidence, limitations and accountable decision.

A release MUST fail if customers cannot independently:

- Complete authentication
- Search products
- Select products
- Manage basket contents
- Select delivery options
- Complete checkout
- Complete payment
- Receive confirmation
- Critical Severity Definition
- Critical defects prevent task completion.

Examples:

Keyboard Trap

Unusable Payment Form

Checkout Inaccessible

Order Cannot Be Submitted

Focus Lost Permanently
A release MUST NOT proceed with unresolved critical defects.

High Severity Definition
Customer completes task but with substantial difficulty.

Examples:

Major Screen Reader Confusion

Missing Announcements

Confusing Recovery Path

Significant Workarounds Required
High severity issues generally require remediation before release.

Medium Severity Definition
Customer experience degraded but completion remains reasonably achievable.

Examples:

Minor Efficiency Impact

Minor Structural Issue

Non-Critical Announcement Problem
Low Severity Definition
Limited customer impact.

Examples:

Minor Content Issue

Minor Labelling Issue

Minor Consistency Issue
Dynamic Behaviour Acceptance
The following MUST be tested:

- Announcements
- Loading States
- Validation
- Errors
- Retry
- Session Timeouts
- Payment Processing
- Acceptance cannot be based solely upon static content.

Screen Reader Acceptance
Testing MUST verify:

NVDA

VoiceOver iOS
as a minimum baseline.

Additional testing SHOULD include:

JAWS

VoiceOver macOS

TalkBack
Keyboard Acceptance
Customers must be able to:

- Navigate
- Search
- Filter
- Sort
- Add To Basket
- Checkout
- Pay
- without a mouse.

Failure of any critical retail journey should block release.

Customer Journey Acceptance
The following journeys MUST pass.

Journey 1: Product Discovery
Customer:

- Searches.
- Filters.
- Sorts.
- Finds products.
Pass if:

- Journey independently achievable.
- Journey 2: Product Evaluation
Customer:

- Opens product.
- Reviews details.
- Understands availability.
- Understands pricing.
Pass if:

- Purchase decision possible.
- Journey 3: Basket Management
Customer:

- Adds products.
- Changes quantities.
- Removes products.
- Reviews totals.
Pass if:

- Basket understandable.
- Journey 4: Checkout
Customer:

- Enters details.
- Selects delivery.
- Reviews order.
- Completes payment.
Pass if:

- Checkout independently achievable.
- Journey 5: Recovery
Customer encounters:

- Validation failure
- Delivery failure
- Payment failure
Pass if:

Recovery achievable.

## Evidence Requirements


Link the release decision to the local baseline, build, scenario results, identified defects and outstanding checks. For each scoped exception, record the reviewing owner, rationale, expiry and retest plan. Critical faults and risks that prevent the task or its recovery remain release blockers.

Every accessibility sign-off SHOULD include:

Accessibility Review

Screen Reader Results

Keyboard Results

Defect Summary

Conformance Assessment

Risk Assessment

Decision
Evidence should be retained.

Accessibility Sign-Off Template
Release Name

Date

Reviewer

Scope

WCAG Status

Screen Reader Status

Keyboard Status

Outstanding Issues

Risk Assessment

Decision
Risk Acceptance Standards
Accessibility risks MUST NOT be accepted if they:

- Prevent task completion
- Prevent payment completion
- Prevent authentication
- Prevent order placement
- Prevent recovery
- Risk acceptance should be exceptional.

Accessibility Debt Standards
Known accessibility issues SHOULD be tracked.

Include:

Issue

Severity

Customer Impact

Remediation Date

Owner
Accessibility debt should be visible and manageable.

Screen Reader Experience Acceptance
The following statements should be true:

I knew where I was.

I understood what happened.

I could recover from problems.

I could complete the journey.

I trusted the result.
If these statements are not true, acceptance should be reconsidered.

Comparable Experience Assessment
Acceptance SHOULD evaluate:

Time To Completion

Error Recovery

Confidence

Understanding

Task Success
rather than WCAG compliance alone.

Screen Reader Experience Gate
A release SHOULD fail if:

- Major announcements missing.
- Dynamic updates undiscoverable.
- Customer orientation lost.
- Recovery impossible.
- These issues often have significant real-world impact.

Acceptance Review Board
Recommended participants:

- Product Owner
- Accessibility Specialist
- QA Lead
- User Research Lead
- Engineering Representative
- Accessibility acceptance should not be a single-person decision.


## Acceptance Criteria

Pass if:

- Applicable WCAG criteria satisfied.
- Critical journeys pass.
- Recovery journeys pass.
- Screen reader journeys pass.
- Keyboard journeys pass.
- Evidence retained.
Fail if:

- Critical journey blocked.
- Recovery unavailable.
- Payment inaccessible.
- Authentication inaccessible.
- Significant customer harm identified.

## Common Anti-Patterns

Automated Testing Equals Acceptance
False assumption.

Component Testing Only
Ignoring customer journeys.

WCAG-Only Evaluation
Ignoring usability.

Accessibility Defects Deferred Indefinitely
Acceptance Without Evidence
Release By Exception Becoming Normal Practice

## Testing Procedure

Compliance Review
Verify:

- WCAG conformance.
- Journey Testing
Verify:

- Customer completion.
- Recovery Testing
Verify:

- Error recovery.
- Screen Reader Testing
Verify:

- Comparable outcomes.
- Final release decision
- Approved

Approved with a time-limited exception

Blocked
Document rationale.


## WCAG 2.2 Mapping

This section supports:

All applicable WCAG 2.2 Success Criteria through verification and acceptance activities.
In particular:

- 3.3.x Error Prevention
- 4.1.3 Status Messages
- 2.4.x Navigation
- 2.1.x Keyboard Access

## BBC Screen Reader UX Mapping

Supports:

- Content Order
- Navigation Structure
- Dynamic Updates
- Recovery Design
- Customer Confidence
- End-to-End Journey Verification

## Relationship to Later Sections

This section establishes the release and acceptance framework for:

- Section 28: Research and Optimisation Requirements
- Section 29: Dark Patterns and Inclusive Experience Review
- Section 30: EN 301 549 Mapping
- Section 31: EAA Annex I Mapping
- Section 34: Evidence, Audit and Assurance Framework
All accessibility conformance claims SHOULD be supported by evidence accepted using the criteria defined in this section.
