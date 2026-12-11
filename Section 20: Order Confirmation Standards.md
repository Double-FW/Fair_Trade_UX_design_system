# Section 20: Order Confirmation Standards

For platform-specific checks on these examples, see [web, iOS and Android pattern tests](Platform_Testing.md).

## Purpose

Order confirmation is the final stage of the retail purchase journey.

It serves several critical purposes:

- Confirming purchase success
- Confirming payment success
- Confirming order details
- Providing fulfilment information
- Establishing customer confidence
- Providing next steps
- Order confirmation is not merely a receipt.

It is the customer's assurance that:

- The retailer received the order
- Payment was processed correctly
- The order will be fulfilled
- Future tracking is available
The objective is:

Customers should leave the purchasing journey with complete confidence about what has happened, what they purchased and what happens next.


## Related Design Guide Phases

This section directly supports:

- [Phase 22: Define Order Confirmation](Designing%20Audio-First%20Retail%20Experiences.md#phase-22-define-order-confirmation)
- [Phase 19: Define Error Handling](Designing%20Audio-First%20Retail%20Experiences.md#phase-19-define-error-handling)
- [Phase 20: Define Retry Journeys](Designing%20Audio-First%20Retail%20Experiences.md#phase-20-define-retry-journeys)
- [Phase 21: Define Dynamic Announcements](Designing%20Audio-First%20Retail%20Experiences.md#phase-21-define-dynamic-announcements)

## Related Customer Journeys

This section applies to:

- Checkout Completion
- Payment Success
- Order Confirmation
- Delivery Tracking
- Collection Tracking
- Order Management
- Customer Services

## Requirement

Order confirmation experiences MUST communicate:

- Purchase success
- Order number
- Purchase summary
- Delivery information
- Collection information (where applicable)
- Payment confirmation
- Next steps
- Support options
Customers MUST understand:

- Whether the order succeeded
- What they purchased
- How much they paid
- When goods will arrive
- How they can track the order
- without requiring follow-up verification.


## Rationale

Customers often experience uncertainty immediately after payment.

Common questions include:

- Did the payment work?
- Was money taken?
- Did the order go through?
- When will the order arrive?
- What happens next?
- Order confirmation should eliminate uncertainty.


## Customer Goal

The customer should always understand:

- Order outcome
- Payment outcome
- Order reference
- Delivery arrangements
- Next actions
- before leaving the confirmation page.


## Poor Implementation

```html
<h1>
    Thank You
</h1>
```
Problems:

- Order status unclear
- No order number
- No delivery information
- No next steps

## Preferred Implementation

```html
<h1>
    Order Confirmed
</h1>
```

```html
<p>
    Order Number:
    12345678
</p>
```

```html
<p>
    Delivery:
    Tuesday 10am to 12pm
</p>
```
Benefits:

- Order status clear
- Next steps clear
- Customer confidence increased

## Reference Implementation

Core Confirmation Structure
```html
<main>

    <h1>
        Order Confirmed
    </h1>

    <p>
        Order Number:
        12345678
    </p>

    <p>
        Confirmation email sent.
    </p>

</main>
```
Expected announcement:

Order Confirmed. Heading level 1.

Order Number 12345678.

Confirmation email sent.

Order Number Standards
Orders MUST provide a unique identifier.

HTML
```html
<section>

    <h2>
        Order Reference
    </h2>

    <p>
        12345678
    </p>

</section>
```
Expected announcement:

Order Reference.

Payment Confirmation Standards
Customers should understand that payment succeeded.

HTML
```html
<section>

    <h2>
        Payment Confirmation
    </h2>

    <p>
        Payment Accepted
    </p>

</section>
```
Expected announcement:

Payment Accepted.

Payment Method Example
```html
<p>
    Visa ending 1234
</p>
```
Expected announcement:

Visa ending 1234.

Order Summary Standards
Customers should be able to review purchased items.

HTML
```html
<section>

    <h2>
        Order Summary
    </h2>

</section>
```
Product Example
```html
<article>

    <h3>
        Co-op Semi-Skimmed Milk
    </h3>

    <p>
        Quantity: 2
    </p>

    <p>
        £4.80
    </p>

</article>
```
Expected announcement:

Co-op Semi-Skimmed Milk.

Quantity 2.

£4.80.

Delivery Confirmation Standards
Delivery commitments should be explicit.

HTML
```html
<section>

    <h2>
        Delivery Details
    </h2>

    <p>
        Tuesday 10am to 12pm
    </p>

</section>
```
Expected announcement:

Tuesday 10am to 12pm.

Delivery Address Example
```html
<section>

    <h2>
        Delivery Address
    </h2>

    <p>
        10 Market Street
        Pershore
    </p>

</section>
```
Customers should be able to verify delivery information.

Collection Confirmation Standards
For click-and-collect services:

HTML
```html
<section>

    <h2>
        Collection Details
    </h2>

    <p>
        Hyde Town Centre Store
    </p>

    <p>
        Available after 2pm tomorrow.
    </p>

</section>
```
Expected announcement:

Hyde Town Centre Store.

Available after 2pm tomorrow.

### Confirmed order and pending order

Show an order-confirmation page only after the order is recorded as confirmed. On navigation, use the page title, main heading and appropriate focus to identify the result. If a pending page changes in place, use one persistent status to announce the new result and keep the order reference and next steps visible.

When payment is known but order creation is pending, explain both facts and provide status checking and support. Confirm receipt delivery only when its own status is known. See [Payment and order outcomes](Section%2019%3A%20Payment%20Standards.md) and [announcement guidance](Section%208%3A%20Announcement%20and%20Live%20Region%20Standards.md).

### Accessible confirmation and receipt messages

Use [Double FW's email accessibility guidance](https://github.com/Double-FW/Accessible-Email-Design/blob/main/Email_Accessibility.md) for order confirmations, receipts, changes, delivery or collection updates, and any follow-up email. Preserve order identity, material costs, next steps, support and available cancellation or returns information in usable HTML and, where supplied, the plain-text version. Avoid exposing unnecessary personal or payment information.

Validate the actual delivered message in supported email clients and with relevant assistive technology, including the destination, tracking, guest lookup and recovery routes. A confirmation page, queued email, dispatched email, delivered message and completed order are distinct states; report only what the actual evidence establishes.

Confirmation Email Standards
Distinguish an order being confirmed, an email being queued and a receipt actually being sent. Provide usable order details and recovery routes on the service even when an email is delayed.

Example
```html
<p>
    Confirmation email sent to
    customer@example.com.
</p>
```
Expected announcement:

Confirmation email sent to customer@example.com.

Order Tracking Standards

### Guest lookup

This host-integrated example submits a reference without making it a credential. The host must independently verify access, request only what it needs, and offer usable help if the customer cannot use the verification route. On failure, show a linked error or a scoped recovery message without exposing another person’s order.

```html
<h1>Find your order</h1>
<form action="/orders/lookup" method="post">
  <label for="order-reference">Order reference</label>
  <p id="order-reference-hint">You can find this in your order receipt.</p>
  <input id="order-reference" name="order-reference" type="text"
         aria-describedby="order-reference-hint" required>
  <button type="submit">Find my order</button>
</form>
<p><a href="/support/orders">Get help finding an order</a></p>
```

Once access is verified, provide descriptive links to tracking, available changes, returns and support. Do not require account creation. Test from a receipt and after the confirmation page has closed, including expired or unavailable verification.


Give guests a way to find order status and tracking after closing confirmation, for example from an accessible receipt and a guest lookup route with proportionate verification. Offer support if lookup or verification fails. Use [Customer Communications and Complaints Standards](Section%2032%3A%20Customer%20Communications%20and%20Complaints%20Standards.md) for cancellation, returns, refunds and complaints.

Customers should be able to continue the journey.

HTML
```html
<a href="/order-tracking">
    Track Order
</a>
```
Expected announcement:

Track Order. Link.

Alternative
```html
<a href="/account/orders">
    View Order History
</a>
```
Expected announcement:

View Order History. Link.

Customer Support Standards
Support options should be visible.

Example
```html
<a href="/support">
    Contact Customer Support
</a>
```
Expected announcement:

Contact Customer Support. Link.

Account Creation Standards
If guest checkout was used:

Account creation should be optional.

Example
```html
<button>
    Create Account Using Order Details
</button>
```
Expected announcement:

Create Account Using Order Details.

Customers should not be forced into account creation.

Mobile Confirmation Standards
Mobile confirmation pages SHOULD prioritise:

Order Confirmed

Order Number

Delivery Information

Track Order

Customer Support
The confirmation must remain concise while preserving critical information.


## Screen Reader Experience


### Entry

Expected announcement:

Order Confirmed. Heading level 1.


### Navigation

Expected announcement:

Order Summary. Heading level 2.

Delivery Details. Heading level 2.


### Interaction

Customer reviews information.


### Success

Expected announcement:

Order confirmed.


### Error

Expected announcement:

Confirmation details unavailable.


### Recovery

Expected announcement:

Use guest order lookup, view order history if signed in, or contact customer support.


## Comparable experience across interaction modes

Visual presentation may communicate:

- Confirmation page
- Success messaging
- Order numbers
- Delivery schedules
- Tracking links
Screen reader customers should receive equivalent understanding through:

- Structure
- Headings
- Explicit confirmations
- Tracking information
- Announcements
- The communication method differs.

The customer outcome should not.

Confirmation Structure Standards
Recommended order:

Order Confirmed

Order Reference

Payment Confirmation

Order Summary

Delivery Information

Tracking

Support Options
This order supports confidence and continuity.


## Acceptance Criteria

Pass if:

- Purchase success explicit.
- Order number available.
- Payment confirmation available.
- Delivery information available.
- Tracking available.
- Support available.
- Confirmation announcements provided.
Fail if:

- Confirmation ambiguous.
- Order number missing.
- Delivery unavailable.
- Tracking unavailable.
- Support unavailable.

## Common Anti-Patterns

Ambiguous Confirmation
Thank You
without order confirmation.

Missing Order Number
Missing Delivery Information
No Tracking Path
Forced Account Creation
Confirmation Without Payment Status

## Testing Procedure


### Keyboard Test

Verify:

- Confirmation page navigable.
- Tracking reachable.
- Support reachable.

### Screen Reader Test

Verify:

- Confirmation announced.
- Order number announced.
- Delivery details accessible.
- Tracking accessible.

### Mobile Screen Reader Test

Verify:

- Confirmation understandable.
- Tracking discoverable.
- Support accessible.

### Retail Scenario Test

Complete purchase.
Confirm payment.
Review order reference.
Review delivery information.
Open tracking.
Locate support information.
Pass if:

- Customer leaves with confidence.
- Future actions clear.
- Order information retrievable.

## WCAG 2.2 Mapping

Supports:

- 1.3.1 Info and Relationships
- 1.3.2 Meaningful Sequence
- 2.4.6 Headings and Labels
- 3.3.4 Error Prevention
- 4.1.2 Name, Role, Value
- 4.1.3 Status Messages

## BBC Screen Reader UX Mapping

Supports:

- Completion Experiences
- Dynamic Updates
- Announced Content
- Recovery Design
- Customer Confidence
- UX Improvements

## Relationship to Later Sections

This section establishes the confirmation model used throughout:

- Section 21: Loading State Standards
- Section 22: Error Handling Standards
- Section 23: Retry Standards
- Section 24: Session Management Standards
- All order confirmation experiences MUST comply with the requirements defined in this section.
