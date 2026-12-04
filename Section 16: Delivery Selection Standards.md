# Section 16: Delivery Selection Standards

For platform-specific checks on these examples, see [web, iOS and Android pattern tests](Platform_Testing.md).

## Purpose

Delivery selection is one of the final decision-making stages before checkout completion.

Customers use delivery experiences to determine:

- How products will arrive
- When products will arrive
- Where products will arrive
- How much delivery will cost
- Whether collection options are available
- For many retail experiences, delivery decisions directly influence purchasing behaviour.

Customers frequently abandon baskets because:

- Delivery costs are unclear
- Delivery slots are unavailable
- Collection options are difficult to understand
- Delivery expectations are unclear
The objective is:

Customers should be able to understand, compare and select delivery options with confidence and without visual interpretation.


## Related Design Guide Phases

This section directly supports:

- Phase 15: Delivery Decisions
- [Phase 18: Define Checkout Experiences](Designing%20Audio-First%20Retail%20Experiences.md#phase-18-define-checkout-experiences)
- [Phase 19: Define Error Handling](Designing%20Audio-First%20Retail%20Experiences.md#phase-19-define-error-handling)
- [Phase 20: Define Retry Journeys](Designing%20Audio-First%20Retail%20Experiences.md#phase-20-define-retry-journeys)
- [Phase 21: Define Dynamic Announcements](Designing%20Audio-First%20Retail%20Experiences.md#phase-21-define-dynamic-announcements)

## Related Customer Journeys

This section applies to:

- Home Delivery
- Next Day Delivery
- Scheduled Delivery
- Click and Collect

The collection option is shown separately for illustration. In a checkout where collection and shipping are alternatives, render this radio alongside Standard and Next Day in the same delivery-method fieldset and form. Give each method and slot a distinct explicit submitted value. Validate eligibility and cost on the server, and show the accepted value and current total at review.

Store Collection
Delivery Slot Booking
Checkout

## Requirement

Delivery experiences MUST communicate:

- Available delivery methods
- Delivery costs
- Delivery dates
- Delivery times
- Collection locations
- Slot availability
- Delivery restrictions
Customers MUST understand:

- Which options are available
- Which option is selected
- What each option costs
- When products will arrive
- What actions are required
- without relying upon visual presentation.


## Rationale

Delivery decisions frequently determine whether a purchase proceeds.

Customers should never need to guess:

- Delivery cost
- Delivery timing
- Collection arrangements
- Availability restrictions
- Delivery information should be explicit and comparable.


## Customer Goal

The customer should always understand:

- Available delivery choices
- Costs
- Timing
- Restrictions
- Selected delivery option
- before proceeding to payment.


## Poor Implementation

```html
<input
    type="radio"
>
```

```html
<label>
    Delivery
</label>
```
Problems:

- Cost unavailable
- Timing unavailable
- Differences unclear
- Selection consequences unknown

## Preferred Implementation

```html
<fieldset>

    <legend>
        Delivery Method
    </legend>

    <input
        id="standard"
        type="radio"
        name="delivery"
        value="standard"
    >

    <label for="standard">
        Standard Delivery
        £4.99
        Arrives within 3 days
    </label>

</fieldset>
```
Benefits:

- Cost communicated
- Timing communicated
- Option understandable

## Reference Implementation

Delivery Method Selection
```html
<fieldset>

    <legend>
        Delivery Method
    </legend>

    <input
        id="standard"
        type="radio"
        name="delivery"
        value="standard"
    >

    <label for="standard">
        Standard Delivery
        £4.99
        Arrives within 3 days
    </label>

    <input
        id="next-day"
        type="radio"
        name="delivery"
        value="next-day"
    >

    <label for="next-day">
        Next Day Delivery
        £6.99
        Arrives tomorrow
    </label>

</fieldset>
```
Click and Collect
```html
<fieldset>

    <legend>
        Collection Method
    </legend>

    <input
        id="collect"
        type="radio"
        name="delivery"
        value="collection"
    >

    <label for="collect">
        Click and Collect
        Free
    </label>

</fieldset>
```
Expected announcement:

Click and Collect. Radio button.

Free.

Delivery Slot Selection Standards

When a slot expires or an address, basket item or delivery method changes, recheck eligibility, the delivery charge and the final total. Keep unaffected details. Describe what changed, offer valid alternatives and return the customer to [order review](Section%2017%3A%20Order%20Summary%20Standards.md) before they commit.

Customers should understand:

- Date
- Time
- Availability
- Cost
- for each delivery slot.

Slot Selection
```html
<fieldset>

    <legend>
        Select Delivery Slot
    </legend>

    <input
        id="slot-1"
        type="radio"
        name="slot"
        value="tue-10-12"
    >

    <label for="slot-1">
        Tuesday 10am to 12pm
        £4.99
    </label>

    <input
        id="slot-2"
        type="radio"
        name="slot"
        value="tue-14-16"
    >

    <label for="slot-2">
        Tuesday 2pm to 4pm
        £6.99
    </label>

</fieldset>
```
Expected announcement:

Tuesday 10am to 12pm. £4.99.

Collection Location Selection
Customers should understand where products will be collected.

HTML
```html
<label for="collection-location">
    Collection Location
</label>
```

```html
<select id="collection-location" name="collection-location">

    <option value="hyde-town-centre">
        Hyde Town Centre
    </option>

    <option value="stockport-retail-park">
        Stockport Retail Park
    </option>

</select>
```
Expected announcement:

Collection Location. Combo box.


## Dynamic Behaviour Example


### Customer Action

Select:

Next Day Delivery


### System Behaviour

Delivery cost changes.

Order total updates.

HTML
```html
<div
    id="delivery-status"
    role="status"
>

</div>
```
JavaScript
```js
deliveryStatus.textContent =
    'Next Day Delivery selected. Delivery cost £6.99. Order total £42.80.';
```

### Expected Outcome

Customer understands:

- Selection succeeded
- Cost changed
- Order total changed

### Expected Announcement

Next Day Delivery selected. Delivery cost £6.99. Order total £42.80.


## Live Region Example

Delivery selections should communicate outcomes.

HTML
```html
<div
    id="delivery-status"
    role="status"
>

</div>
```
JavaScript
```js
deliveryStatus.textContent =
    'Tuesday 10am to 12pm delivery slot selected.';
```

### Expected Announcement

Tuesday 10am to 12pm delivery slot selected.

Delivery Availability Standards
Delivery availability can change dynamically.

Customers should be informed.

Example
```js
deliveryStatus.textContent =
    'Selected delivery slot is no longer available.';
```
Expected announcement:

Selected delivery slot is no longer available.


### Recovery

```js
deliveryStatus.textContent =
    'Please choose another delivery slot.';
```
Expected announcement:

Please choose another delivery slot.

Delivery Cost Standards
Delivery costs should be explicit.

Preferred:

```html
<p>
    Delivery Cost £4.99
</p>
```
Avoid:

```html
<p>
    Delivery Available
</p>
```
without pricing information.

Free Delivery Example
```html
<p>
    Free Delivery
</p>
```
Expected announcement:

Free Delivery.

Threshold Example
```html
<p>
    Spend £10 more to qualify for free delivery.
</p>
```
Expected announcement:

Spend £10 more to qualify for free delivery.

Delivery Restrictions Standards
Customers should understand restrictions before checkout completion.

Example
```html
<p>
    Frozen products unavailable for next day delivery.
</p>
```
Expected announcement:

Frozen products unavailable for next day delivery.

Store Collection Standards
Customers should understand:

- Collection location
- Collection availability
- Collection hours
- Example
```html
<section>

    <h2>
        Collection Information
    </h2>

    <p>
        Available for collection after 2pm tomorrow.
    </p>

</section>
```
Expected announcement:

Available for collection after 2pm tomorrow.

Mobile Delivery Selection Example
Mobile delivery flows SHOULD remain task-focused.

Preferred sequence:

Delivery Method

↓

Delivery Slot

↓

Delivery Summary

↓

Payment
Avoid combining all delivery decisions on a single complex screen.

Delivery Summary Example
```html
<section>

    <h2>
        Delivery Summary
    </h2>

    <p>
        Tuesday 10am to 12pm
    </p>

    <p>
        Delivery Cost £4.99
    </p>

</section>
```
Expected announcement:

Delivery Summary. Heading level 2.

Tuesday 10am to 12pm.

Delivery Cost £4.99.


## Screen Reader Experience


### Entry

Expected announcement:

Delivery Method. Group.


### Navigation

Expected announcement:

Standard Delivery. Radio button.

Next Day Delivery. Radio button.


### Interaction

Customer selects:

Next Day Delivery.


### Success

Expected announcement:

Next Day Delivery selected. Delivery cost £6.99.


### Error

Expected announcement:

Selected delivery slot is no longer available.


### Recovery

Expected announcement:

Please choose another delivery slot.


## Comparable experience across interaction modes

Visual presentation may communicate:

- Delivery choices
- Costs
- Dates
- Availability indicators
- Slot availability
Screen reader customers should receive equivalent understanding through:

- Structured options
- Announcements
- Status messaging
- Explicit pricing
- The communication method differs.

The customer outcome should not.

Delivery Structure Standards
Recommended order:

Delivery Method

Delivery Cost

Delivery Slot

Collection Information

Restrictions

Delivery Summary

Continue to Payment
This order supports informed decision-making.


## Acceptance Criteria

Pass if:

- Delivery methods understandable.
- Costs explicit.
- Delivery slots understandable.
- Selection announcements provided.
- Availability changes communicated.
- Collection options accessible.
- Restrictions communicated.
Fail if:

- Costs hidden.
- Availability changes silent.
- Delivery consequences unclear.
- Recovery unavailable.

## Common Anti-Patterns

Price Hidden Until Payment
Delivery Slot Unavailable Without Warning
Collection Restrictions Not Communicated
Silent Delivery Cost Changes
Ambiguous Delivery Options
Premium
instead of:

Next Day Delivery £6.99.

## Testing Procedure


### Keyboard Test

Verify:

- Delivery methods selectable.
- Delivery slots reachable.
- Collection locations operable.

### Screen Reader Test

Verify:

- Delivery options announced.
- Delivery costs announced.
- Slot changes announced.
- Restrictions communicated.

### Mobile Screen Reader Test

Verify:

- Delivery flow understandable.
- Task progression clear.
- Summary understandable.

### Retail Scenario Test

Select standard delivery.
Change to next day delivery.
Select delivery slot.
Trigger unavailable slot.
Recover.
Change to collection.
Review summary.
Pass if:

- Customer understands every delivery decision.
- Costs and implications clear.
- Recovery supported.

## WCAG 2.2 Mapping

Supports:

- 1.3.1 Info and Relationships
- 1.3.2 Meaningful Sequence
- 2.4.6 Headings and Labels
- 3.2.2 On Input
- 3.3.2 Labels or Instructions
- 4.1.2 Name, Role, Value
- 4.1.3 Status Messages

## BBC Screen Reader UX Mapping

Supports:

- Decision-Making Experiences
- Dynamic Updates
- Announced Content
- Recovery Design
- State Changes
- UX Improvements

## Relationship to Later Sections

This section establishes the delivery model used throughout:

- Section 17: Order Summary Standards
- Section 18: Checkout Flow Standards
- Section 19: Payment Standards
- Section 20: Order Confirmation Standards
- All delivery implementations MUST comply with the requirements defined in this section.
