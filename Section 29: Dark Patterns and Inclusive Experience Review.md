# Section 29: Dark Patterns and Inclusive Experience Review

For platform-specific checks on these examples, see [web, iOS and Android pattern tests](Platform_Testing.md).

## Purpose

Accessibility is not solely concerned with whether customers can use a service.

Accessibility is also concerned with whether customers can make informed decisions without manipulation, coercion or unnecessary pressure.

A service can be:

- WCAG conformant
- Technically accessible
- Screen reader compatible
- and still deliver a poor customer experience through manipulative design practices.

This section establishes standards for identifying, preventing and remediating dark patterns that may disproportionately affect disabled customers.

The objective is:

Customers should make decisions freely, confidently and with informed consent.

Accessibility should support customer autonomy.

Not exploit customer vulnerability.


## Related Design Guide Phases

This section applies to:

- All Design Guide Phases
- All Implementation Sections
- All Research Activities
- All Acceptance Reviews

## Related Customer Journeys

This section applies to:

- Product Discovery
- Product Comparison
- Basket Management
- Delivery Selection
- Checkout
- Payment
- Order Confirmation
- Account Management
- Customer Support
- Complaints
- Subscription Management

## Requirement

Experiences MUST NOT:

- Mislead customers
- Manipulate customer decisions
- Hide important information
- Introduce unnecessary urgency
- Obscure costs
- Obstruct cancellation
- Obstruct complaint submission
Customers MUST be able to:

- Understand choices
- Make informed decisions
- Reverse decisions
- Access support
- Withdraw consent
- without unnecessary effort.


## Rationale

Disabled customers may be disproportionately affected by:

- Cognitive load
- Time pressure
- Confusing interfaces
- Misleading messaging
- Hidden functionality
- Dark patterns can create barriers even when interfaces are technically accessible.

Accessibility must address customer outcomes, not merely compliance.


## Customer Goal

The customer should always understand:

- What choices exist
- What each choice means
- What costs apply
- What commitments are being made
- How decisions can be changed
- without manipulation.

Inclusive Experience Principles
Experiences should support:

Transparency

↓

Autonomy

↓

Confidence

↓

Trust

↓

Completion
The retail experience should help customers achieve goals.

Not exploit behavioural vulnerabilities.

Dark Pattern Categories
The following practices SHOULD be considered accessibility risks.

Hidden Information
Critical information is difficult to locate.

Examples:

- Hidden delivery charges
- Hidden subscription costs
- Hidden cancellation options
Customer impact:

Reduced understanding

Poor decision-making

Loss of trust
Confirmshaming
Language attempts to guilt customers into accepting an option.

Example:

No thanks, I don't want to save money.
Customer impact:

Pressure

Manipulation

Reduced confidence
Preferred:

- Continue Without Offer
- Forced Urgency
- Artificial urgency pressures customers into making decisions.

Examples:

Buy Now!

Only Seconds Remaining!
when no real timing constraint exists.

Customer impact:

Stress

Anxiety

Poor decision-making
Forced Continuity
Customers become enrolled in ongoing payments without sufficient awareness.

Examples:

Free Trial

↓

Automatic Charging
without clear communication.

Customer impact:

- Unexpected financial commitment
- Obstructed Cancellation
- Cancellation significantly harder than enrolment.

Examples:

Join in One Click

Cancel Through Customer Support Only
Customer impact:

- Loss of control
- Hidden Costs
- Additional costs appear late in the journey.

Examples:

- Delivery fees
- Service charges
- Handling fees
Customer impact:

- Reduced trust
- Retail Experience Standards
- Retail journeys SHOULD reveal costs progressively and transparently.

Customers should always understand:

Product Cost

↓

Delivery Cost

↓

Discounts

↓

Taxes

↓

Total Cost
before payment commitment.

Checkout Integrity Standards
Customers should never be surprised by:

- New costs
- New requirements
- New obligations
- during final checkout steps.

Poor Example
£20 Basket

↓

£32 Checkout Total
with insufficient explanation.

Preferred Example
Basket £20

Delivery £4.99

Taxes £2.01

Total £27.00
Accessibility-Specific Dark Patterns
Certain dark patterns disproportionately affect disabled customers.

Timeout Pressure
Customers rushed by aggressive countdowns.

Auto-Advancing Interfaces
Pages changing unexpectedly.

Focus Theft
Unexpected focus movement that influences actions.

Excessive Dialogs
Multiple interruptions disrupting customer understanding.

Ambiguous Buttons
Continue
instead of:

- Continue To Payment
- Consent Standards
Customers must understand:

- What data is collected
- Why it is collected
- What choices exist
Consent should be:

Specific

Informed

Voluntary

Reversible
Subscription Standards
Subscription commitments MUST communicate:

- Cost
- Frequency
- Renewal arrangements
- Cancellation arrangements
- Example
```html
<p>
    £9.99 per month.
    Cancel at any time.
</p>
```
Expected outcome:

Clear customer understanding.

Promotion Standards
Promotions should be understandable.

Customers should know:

- Eligibility
- Restrictions
- Expiry
- Savings
- without extensive investigation.

Basket Standards
Basket reviews SHOULD clearly communicate:

- Product costs
- Discounts
- Delivery costs
- Final totals
- Hidden pricing behaviour should be considered a serious accessibility concern.

Complaint Submission Standards
Customers should be able to:

- Raise complaints
- Track complaints
- Escalate complaints
- without unnecessary barriers.

Complaint processes MUST NOT:

- Hide contact mechanisms
- Require excessive effort
- Use inaccessible channels
- Customer Support Standards
Support options SHOULD be:

- Discoverable
- Accessible
- Comparable
Customers should understand:

- How to obtain help
- When support is available
- Alternative contact methods
- Research Validation Standards
Research SHOULD evaluate:

Did customers feel pressured?

Did customers feel confused?

Did customers understand costs?

Did customers understand commitments?

Did customers trust the outcome?
Customer trust is an accessibility outcome.

Dynamic Behaviour Review
Review all experiences for:

- Unexpected navigation
- Unexpected announcements
- Unexpected transitions
- Manipulative timing
- Accessibility and manipulation often intersect.

Screen Reader Experience Review
Review whether customers understand:

Choices

Costs

Commitments

Consequences
without requiring additional investigation.

Inclusive Review Checklist
Review:

Discoverability

Transparency

Honesty

Control


### Recovery


Consent

Trust
for all major customer journeys.

Comparable Experience Assessment
Customers using assistive technologies should receive:

Comparable Information

Comparable Choice

Comparable Understanding

Comparable Control
to customers not using assistive technologies.

Dark Pattern Severity Model
Critical
Causes:

- Financial harm
- Informed consent failure
- Significant customer detriment
- High
- Significant manipulation.

Medium
Increased confusion or reduced understanding.

Low
Minor transparency issue.

Review Board Recommendations
Dark pattern reviews SHOULD include:

- Accessibility Specialist
- UX Researcher
- Product Owner
- Legal Representative
- Customer Experience Representative
- This reduces organisational blind spots.


## Acceptance Criteria

Pass if:

- Costs transparent.
- Commitments understandable.
- Consent informed.
- Cancellation achievable.
- Support discoverable.
- Complaint routes accessible.
- No manipulative patterns identified.
Fail if:

- Costs hidden.
- Consent unclear.
- Cancellation obstructed.
- Customers pressured.
- Customer autonomy reduced.

## Common Anti-Patterns

Hidden Delivery Charges
Confirmshaming
Forced Registration
Without legitimate justification.

Hidden Cancellation
False Urgency
Subscription Traps
Complaint Avoidance Design
Accessibility Compliance Used As A Substitute For Ethical Design
Technically accessible does not necessarily mean customer-centred.


## Testing Procedure

Design Review
Verify:

- Transparency.
- Customer control.
- Research Review
Verify:

- Customer understanding.
- Customer confidence.
- Journey Review
Verify:

- Costs visible.
- Commitments visible.
- Recovery available.
- Accessibility Review
Verify:

- No accessibility-related manipulation exists.
- WCAG 2.2 Relationship
- WCAG compliance alone does not identify many dark patterns.

This section extends beyond WCAG to evaluate:

Trust

Transparency

Autonomy

Customer Welfare
while reinforcing requirements related to:

- Predictability
- Error Prevention
- User Control
- Understandability
- EN 301 549 Relationship
This section complements EN 301 549 by evaluating whether accessible experiences remain:

- Fair
- Transparent
- Customer-centred
- rather than merely technically conformant.


## BBC Screen Reader UX Mapping

Supports:

- Content Understanding
- Recovery Design
- Navigation Predictability
- Customer Confidence
- End-to-End Journey Quality
- Success Definition
The objective is not merely:

Accessible Interaction
The objective is:

Accessible

Transparent

Trustworthy

Inclusive
customer experiences.


## Relationship to Later Sections

This section establishes the ethical review framework for:

- Section 30: EN 301 549 Mapping
- Section 31: European Accessibility Act Annex I Mapping
- Section 32: Customer Communications and Complaints Standards
- Section 33: Accessibility Statements and Conformance Claims
- Section 37: Accessibility Governance Operating Model
- All accessibility governance activities SHOULD consider the principles defined in this section.
