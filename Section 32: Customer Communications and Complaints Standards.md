# Section 32: Customer Communications and Complaints Standards

For platform-specific checks on these examples, see [web, iOS and Android pattern tests](Platform_Testing.md).

## Purpose

Accessibility responsibilities do not end when the customer leaves the website or mobile application.

Customers continue to interact with retailers through:

- Order confirmations
- Delivery updates
- Returns processes
- Refund communications
- Customer support interactions
- Complaints processes
- Product recalls
- Service notifications
- Account communications
An accessible retail service must ensure that customers can:

- Receive information
- Understand information
- Request assistance
- Raise concerns
- Escalate complaints
- Obtain resolution
- without encountering accessibility barriers.

The objective is:

Customers should be able to communicate with the retailer and receive communications from the retailer through accessible, understandable and effective channels.


## Relationship to Previous Sections

This section extends accessibility requirements beyond:

Discovery

↓

Purchase

↓

Order Completion
into:

Support

↓

Returns

↓

Complaints

↓

Resolution

↓

Ongoing Customer Relationships

## Related Design Guide Phases

This section applies to:

- All Design Guide Phases
- All Customer Support Journeys
- All Communication Channels
- Related Implementation Sections
This section complements:

Section 20 Order Confirmation

Section 22 Error Handling

Section 23 Retry Standards

Section 24 Session Management

Section 31 EAA Mapping

## Requirement

Customer communications MUST be:

- Accessible
- Understandable
- Discoverable
- Actionable
- Inclusive
Customers MUST be able to:

- Contact support
- Raise complaints
- Request assistance
- Access alternative formats
- Understand responses
- Escalate unresolved issues
- without requiring assistance from another person.


## Rationale

Many organisations focus accessibility investment on:

Website

Application

Checkout
while overlooking:

Support

Complaints

Returns

Customer Service
These are often the moments when accessibility matters most.

Customers frequently require support when:

- Problems occur
- Orders fail
- Deliveries go wrong
- Refunds are required
- Accessibility barriers are encountered
- Communication channels must remain accessible.


## Customer Goal

The customer should always understand:

- How to obtain assistance
- How to raise a complaint
- What happens next
- How long resolution may take
- How to escalate concerns
- without uncertainty.

Accessible Communications Principles
Customer communications SHOULD support:

Understanding

↓

Action

↓

Resolution

↓

Confidence

↓

Trust
The purpose of communication is not simply information delivery.

The purpose is successful customer outcomes.

Communication Channels
Organisations SHOULD support accessible communication through appropriate channels.

Examples may include:

- Email
- Web Forms
- Live Chat
- Messaging Services
- Telephone
- Relay Services
- Video Relay Services
- Postal Communications
Customers should not be forced into a single communication mechanism when reasonable alternatives exist.

Communication Discoverability Standards
Customers should easily discover:

Contact Us

Help

Support

Complaints

Accessibility Support
Support channels MUST NOT be hidden.

Contact Information Standards
Customers should understand:

- Available channels
- Hours of operation
- Expected response times
- Escalation routes
- Example
```html
<section>

    <h2>
        Customer Support
    </h2>

    <p>
        Email support available 24 hours.
    </p>

    <p>
        Typical response within 2 working days.
    </p>

</section>
```
Expected outcome:

Customers understand support availability.

### Email across customer communications

Use [Double FW's email accessibility guidance](https://github.com/Double-FW/Accessible-Email-Design/blob/main/Email_Accessibility.md) for offers and product information, account messages, order and delivery updates, complaints, returns, refunds, cancellations and support. Preserve essential facts, qualifications and actions across accessible HTML and any plain-text version. Make links descriptive and maintain accessible alternatives when a customer cannot use email or an emailed attachment.

Review the final message and actual delivery pipeline in the supported client and assistive-technology combinations. Follow links and verify the linked service journey separately; delivery, opens and clicks do not prove comprehension or resolution. Observe applicable customer communication preferences and distinguish optional marketing from essential service information without claiming a universal legal rule.

Accessible Email Standards
Emails SHOULD:

- Use semantic structure
- Use meaningful headings
- Use descriptive links
- Avoid image-only content
- Avoid inaccessible attachments
- Customers should be able to understand email content using assistive technologies.

Order Communications Standards
The following communications SHOULD be accessible:

Order Confirmation

Order Updates

Delivery Updates

Collection Notifications

Delivery Failure Notifications
Customers should understand:

- What happened
- What happens next
- What action is required
- Returns Communications Standards

### Guest returns and accessible documents

Provide a route from [guest order lookup](Section%2020%3A%20Order%20Confirmation%20Standards.md) to return eligibility, instructions, label or a usable alternative, refund status and support. Use clear, named links. Keep essential instructions in accessible HTML even where a shipping label or document is also supplied. State what must be printed, what can be shown on a phone, and what help is available to a shopper who cannot use either route.

```html
<h1>Return an item</h1>
<p>Choose an item from the verified order to see its return options.</p>
<p><a href="/orders/returns/instructions">Read return instructions</a></p>
<p><a href="/support/returns">Get help returning an item</a></p>
```

These routes represent host destinations scoped to the verified guest order. Verify current eligibility, label access and return status before displaying a successful outcome.


Keep guest order access usable after purchase. From the receipt and guest lookup, let the customer find tracking, cancellation where available, return instructions, an accessible label or alternative, refund status and the complaints route. Use verification appropriate for the order and offer an accessible support alternative when self-service or verification fails. Keep account creation optional for guest recovery. See [Order Confirmation Standards](Section%2020%3A%20Order%20Confirmation%20Standards.md).

Customers should be able to:

- Request returns
- Obtain return instructions
- Access return labels
- Understand refund status
- without accessibility barriers.

Example
Customers should understand:

How to Return

Where to Return

Refund Timescales

Support Options
without needing additional assistance.

Refund Communications Standards
Refund communications SHOULD communicate:

- Amount refunded
- Refund method
- Expected processing time
- Contact options
- Example
- Refund Approved

£25.00

Expected within 5 working days
Expected outcome:

Customer understands refund status.

Complaint Handling Standards
Complaint submission SHOULD be as accessible as standard customer interactions.

Customers MUST be able to:

- Submit complaints
- Track complaint progress
- Provide evidence
- Escalate complaints
- Receive decisions
- without barriers.

Complaint Submission Standards
Customers should be able to submit complaints through accessible formats.

Examples include:

- Accessible Web Forms
- Email
- Telephone
- Relay Services
- where appropriate.

Complaint Form Requirements

Use named fields, explicit labels and the accessible error and recovery behaviour in [Validation Standards](Section%205%3A%20Validation%20Standards.md). Where an upload is offered, explain the format, size and accessible alternative. On successful submission, retain a case reference and a usable status or escalation route. If submission fails, preserve safe information and offer a retry or contact route.

Supports:

Labels

Validation

Error Recovery

Accessible Submission
As defined in:

Section 4 Forms

Section 5 Validation

Section 22 Error Handling
Complaint Tracking Standards
Customers SHOULD receive:

- Reference Number
- Complaint Status
- Progress Updates
- Resolution Information
- Example
- Complaint Reference 12345

Status: Under Review
Expected outcome:

Customer understands progress.

Accessibility Complaints
Customers should be able to report accessibility barriers directly.

Example
Report Accessibility Issue
Support mechanism should be discoverable.

Accessibility Complaint Workflow
Recommended:

Issue Reported

↓

Review

↓

Response

↓

Remediation

↓

Customer Update

↓

Closure
Escalation Standards
Customers SHOULD understand:

- How to escalate
- When escalation is appropriate
- What happens after escalation
- Escalation routes should not be hidden.

Support Response Standards
Support responses SHOULD:

- Use plain language
- Avoid technical jargon
- Explain outcomes
- Identify next actions
Preferred:

Your refund has been approved.
Avoid:

- Financial reconciliation process completed.
- Alternative Formats
- Customers SHOULD be able to request information in alternative formats.

Examples may include:

- Accessible PDF
- HTML
- Large Print
- Audio
- Braille (where appropriate)
- Accessibility Support Standards
Accessibility-related enquiries SHOULD receive:

- Appropriate triage
- Accessibility expertise
- Reasonable response times
- Accessibility concerns should not be treated as general support issues.

Product Recall Communications
Product recall information MUST be accessible.

Customers should understand:

- Affected products
- Risks
- Required actions
- Support arrangements
- without barriers.

Service Disruption Communications
Customers should be informed when:

- Services unavailable
- Features degraded
- Accessibility issues identified
Communications should explain:

Issue

↓

Impact

↓

Expected Resolution

↓

Support Options
Customer Confidence Standards
Communications SHOULD allow customers to state:

I understand what happened.

I know what to do next.

I know how to obtain help.

I understand the outcome.

## Screen Reader Experience

Customers should be able to:

- Read support content
- Submit complaints
- Review complaint updates
- Understand decisions
- Escalate issues
- using assistive technologies.

Mobile Communication Standards
Support journeys SHOULD function effectively on:

Mobile Websites

Mobile Applications

Email Clients

Assistive Technologies
EN 301 549 Mapping
Supports:

- Clause 12
- Documentation and Support Services

Clause 13
Communication Services
EAA Mapping
Supports:

Annex I Section III(d)

Accessible Support Services
and contributes evidence towards:

Accessible Customer Communications

Accessible Information Provision
Verification
Support journeys SHOULD be tested using:

Screen Reader Testing

Keyboard Testing

Customer Journey Testing

Complaint Journey Testing

## Evidence Requirements

Recommended evidence:

Support Journey Results

Complaint Journey Results

Accessibility Issue Tracking

Support Accessibility Assessment

Customer Feedback

## Acceptance Criteria

Pass if:

- Support discoverable.
- Complaint submission accessible.
- Escalation accessible.
- Communications understandable.
- Accessibility complaints supported.
- Alternative formats available.
- Status updates accessible.
Fail if:

- Support inaccessible.
- Complaints cannot be submitted.
- Escalation unavailable.
- Communication inaccessible.
- Accessibility concerns cannot be reported.

## Common Anti-Patterns

Telephone-Only Support
Complaint Submission Requiring Inaccessible Channels
Hidden Escalation Routes
Image-Only Communications
Accessibility Complaints Treated As General Support Requests
Alternative Formats Unavailable
Support Information Difficult To Find
Audit Procedure
Verify:

Support Available

↓

Accessible

↓

Understandable

↓

Trackable

↓

Escalatable

↓

Resolvable
for all support journeys.

Success Definition
The objective is not merely:

Accessible Purchasing
The objective is:

Accessible Purchasing

+

Accessible Support

+

Accessible Complaint Resolution

+

Accessible Customer Relationships
throughout the entire customer lifecycle.


## Relationship to Later Sections

This section establishes the framework for:

- Section 33: Accessibility Statements and Conformance Claims
- Section 34: Evidence, Audit and Assurance Framework
- Section 36: Third-Party Supplier Governance
- Section 37: Accessibility Governance Operating Model
- All customer communications SHOULD comply with the principles defined in this section.
