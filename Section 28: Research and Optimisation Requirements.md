# Section 28: Research and Optimisation Requirements

## Purpose

Accessibility cannot be fully validated through standards, code reviews or conformance testing alone.

Real customer experiences must be observed, evaluated and understood.

This section defines the research and optimisation requirements used to ensure that retail experiences support:

- Comparable understanding
- Comparable confidence
- Comparable control
- Comparable completion
- for customers with disabilities.

The objective is:

Accessibility should be validated through direct customer experience, not solely through technical conformance.

Research should be treated as a continuous activity rather than a one-time validation exercise.


## Related Design Guide Phases

This section applies to:

- All Design Guide Phases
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
- Account Management
- Customer Support

## Requirement

Accessibility research MUST be used to:

- Validate customer outcomes
- Identify usability barriers
- Prioritise improvements
- Inform design decisions
- Verify comparable experiences
Research MUST NOT be limited to:

- Compliance testing
- Internal reviews
- Automated testing
- Real customer participation is required.


## Rationale

Accessibility issues frequently emerge only during real-world usage.

Examples include:

- Excessive verbosity
- Poor task efficiency
- Confusing announcements
- Unclear recovery paths
- Reduced customer confidence
- Many of these issues may not violate WCAG but still create inferior experiences.


## Customer Goal

The customer should be able to:

- Complete journeys independently
- Recover from problems
- Trust the outcomes
- Achieve goals efficiently
- Research activities should evaluate these outcomes directly.

Research Principles
Accessibility research SHOULD focus on:

Customer Outcomes

↓

Task Completion

↓

Journey Quality

↓

Customer Confidence

↓

Continuous Improvement
The objective is not merely defect discovery.

The objective is experience optimisation.

Research Programme Requirements
Every retail service SHOULD maintain an ongoing accessibility research programme.

The programme should include:

- Discovery research
- Usability testing
- Comparative testing
- Regression testing
- Continuous improvement reviews
- Research should occur throughout the product lifecycle.

Research Participant Requirements
Research participants SHOULD include customers who:

- Use screen readers
- Use screen magnification
- Use voice input
- Use keyboard-only navigation
- Have cognitive disabilities
- Have dexterity impairments
- Have low vision
- Have hearing impairments
- Representation matters.

No single participant group represents all disabled customers.

Minimum Research Representation
Recommended minimum representation:

Screen Reader Users

Keyboard-Only Users

Low Vision Users

Cognitive Accessibility Participants
Additional representation SHOULD be included whenever practical.

Screen Reader Research Standards
Testing SHOULD include participants using:

NVDA

JAWS

VoiceOver macOS

VoiceOver iOS

TalkBack
Research should reflect real usage patterns rather than laboratory assumptions.

Research Frequency Standards
Accessibility research SHOULD occur:

Discovery Phase

Design Validation

Pre-Release Validation

Post-Release Review

Major Feature Release

Annual Accessibility Review
Accessibility validation is not a one-time activity.

Dynamic Behaviour Research
Research MUST assess:

- Announcements
- Loading states
- Validation
- Errors

### Recovery

Checkout progression
Payment processing
Static content review is insufficient.

Task-Based Research Standards
Participants should complete realistic customer journeys.

Example
Customer task:

Purchase two bottles of milk for home delivery.
Not:

- Test the search field.
- Research should focus on goals rather than components.

Research Scenario 1: Product Discovery
Objective
Evaluate product discovery.

Scenario
Search for milk.
Apply filters.
Compare products.
Select preferred option.
Evidence Collected
Time to completion
Errors encountered
Confidence level
Completion outcome
Research Scenario 2: Checkout Completion
Objective
Evaluate purchase completion.

Scenario
Add products.
Review basket.
Select delivery.
Enter payment information.
Complete purchase.
Evidence Collected
Completion rate
Recovery success
Customer confidence
Research Scenario 3: Error Recovery
Objective
Evaluate recovery journeys.

Scenario
Trigger invalid postcode.
Trigger payment error.
Trigger unavailable delivery slot.
Evidence Collected
Recovery success
Recovery time
Frustration indicators
Comparative Experience Research
Research SHOULD evaluate whether disabled customers achieve outcomes comparable to non-disabled customers.

Measures may include:

Completion

Understanding

Confidence

Control


### Recovery

The objective is comparable outcomes.

Not identical interaction patterns.

Customer Confidence Assessment
Participants SHOULD be asked:

Did you understand what happened?

Did you know what to do next?

Did you trust the result?

Would you complete this purchase independently?
Confidence is a critical accessibility indicator.

Research Metrics
Recommended metrics include:

- Completion Rate
- Error Rate
- Recovery Rate
- Task Success Rate
- Time to Completion
- Confidence Score
- Satisfaction Score
- Metrics should support prioritisation.

Qualitative Findings Standards
Research should record:

- Pain points
- Unexpected behaviour
- Confusing terminology
- Recovery challenges
- Participant suggestions
- Narrative data often reveals issues missed by metrics.

Optimisation Requirements
Accessibility issues identified through research SHOULD result in:

Issue

↓

Analysis

↓

Remediation

↓

Retest

↓

Verification
Accessibility findings should feed directly into the product backlog.

Prioritisation Framework
Issues SHOULD be prioritised based on:

Customer Harm

Task Impact

Journey Impact

Frequency

Severity
Priority should not be based solely upon WCAG conformance.

Accessibility Analytics Standards
Where analytics are used, organisations SHOULD monitor:

- Search abandonment
- Basket abandonment
- Checkout abandonment
- Error frequency
- Retry frequency
- Session timeout frequency
- Data may identify accessibility barriers at scale.

Optimisation Cycle
Recommended process:

Research

↓

Findings

↓

Remediation

↓

Retest

↓

Measure

↓

Optimise
Accessibility improvement should be continuous.

Research Evidence Requirements
Every research activity SHOULD capture:

Objective

Participant Profile

Journey

Findings

Recommendations

Priority

Outcome
Evidence should be retained.

Screen Reader Experience Evaluation
Research SHOULD evaluate whether participants can state:

I knew where I was.

I understood what happened.

I knew what to do next.

I could recover from problems.

I trusted the outcome.
If not, optimisation may be required.

Mobile Research Standards
Mobile testing SHOULD include:

- VoiceOver iOS
- TalkBack Android
Research should evaluate:

- Touch exploration
- Gesture navigation
- Mobile checkout
- Mobile payment
- Mobile recovery
- Continuous Improvement Standards
Accessibility should be treated as:

Measure

↓

Learn

↓

Improve

↓

Validate

↓

Repeat
rather than:

Build

↓

Test Once

↓

Release
Research Programme Governance
Recommended participants:

- User Research Lead
- Accessibility Specialist
- Product Owner
- Design Lead
- Engineering Representative
- Accessibility research should influence product decisions.


## Acceptance Criteria

Pass if:

- Disabled customers included.
- Critical journeys evaluated.
- Findings documented.
- Improvements prioritised.
- Retesting completed.
- Evidence retained.
Fail if:

- Research omitted.
- Participants unrepresentative.
- Findings ignored.
- Improvements unverified.

## Common Anti-Patterns

Compliance Without Research
Internal Staff As Sole Participants
One-Off Accessibility Studies
Research Without Remediation
Measuring Defects Rather Than Experiences
Ignoring Confidence And Trust

## Testing Procedure

Research Review
Verify:

- Representation adequate.
- Critical journeys included.
- Findings Review
Verify:

- Outcomes documented.
- Recommendations prioritised.
- Remediation Review
Verify:

- Improvements implemented.
- Validation Review
Verify:

Improvements retested.

## WCAG 2.2 Mapping

Supports verification and optimisation across all applicable WCAG Success Criteria through evidence gathered from real customer interactions.

Particularly strengthens understanding of:

- 3.3.x Input Assistance
- 2.4.x Navigation
- 4.1.3 Status Messages
- 3.2.x Predictability

## BBC Screen Reader UX Mapping

Supports:

- Content Order
- Navigation Structure
- Dynamic Updates
- Recovery Design
- Customer Confidence
- End-to-End Journey Validation
- Research Success Definition
The objective of research is not:

No Defects Found
The objective is:

Comparable Understanding

Comparable Confidence

Comparable Control

Comparable Completion
for customers with disabilities.


## Relationship to Later Sections

This section establishes the research and optimisation framework for:

- Section 29: Dark Patterns and Inclusive Experience Review
- Section 30: EN 301 549 Mapping
- Section 31: EAA Annex I Mapping
- Section 34: Evidence, Audit and Assurance Framework
- Section 35: Inclusive Research and Customer Validation
All conformance and governance activities SHOULD be informed by research evidence gathered according to the requirements defined in this section.
