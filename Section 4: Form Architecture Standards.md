# Section 4: Form Architecture Standards

For platform-specific checks on these examples, see [web, iOS and Android pattern tests](Platform_Testing.md).

## Purpose

Forms are the foundation of most retail customer journeys.

Customers use forms to:

- Search for products
- Sign in
- Register accounts
- Manage personal details
- Enter delivery addresses
- Select delivery options
- Provide payment details
- Complete purchases
For sighted customers, form structure is often communicated through:

- Visual grouping
- White space
- Layout
- Typography
- Validation styling
- Visual confirmation
Screen reader customers require equivalent information through semantic structure and predictable behaviour.

This section defines the implementation requirements for audio-first retail forms.


## Related Design Guide Phases

This section directly supports:

- [Phase 14: Define Validation Experiences](Designing%20Audio-First%20Retail%20Experiences.md#phase-14-define-validation-experiences)
- [Phase 15: Define Authentication Journeys](Designing%20Audio-First%20Retail%20Experiences.md#phase-15-define-authentication-journeys)
- [Phase 16: Accessible Authentication Strategy](Designing%20Audio-First%20Retail%20Experiences.md#phase-16-accessible-authentication-strategy)
- [Phase 13: Define Basket Behaviour](Designing%20Audio-First%20Retail%20Experiences.md#phase-13-define-basket-behaviour)
- [Phase 18: Define Checkout Experiences](Designing%20Audio-First%20Retail%20Experiences.md#phase-18-define-checkout-experiences)
- [Phase 22: Define Order Confirmation](Designing%20Audio-First%20Retail%20Experiences.md#phase-22-define-order-confirmation)

## Related Customer Journeys

This section applies to:

- Sign In
- Registration
- Password Reset
- Product Search
- Basket Management
- Delivery Selection
- Checkout
- Payment
- Order Confirmation
- Account Management

## Requirement

Every retail form MUST provide:

- Clear purpose
- Explicit labels
- Logical groupings
- Helpful instructions
- Validation support
- Error recovery
- Confirmation of successful completion
- Customers MUST be able to complete forms without relying on visual interpretation.


## Rationale

Retail forms represent some of the highest-friction interactions within digital experiences.

Customers frequently abandon journeys because they:

- Cannot understand what is required
- Cannot identify errors
- Cannot recover from mistakes
- Lose confidence in the process
Poor form architecture disproportionately affects:

- Screen reader users
- Keyboard-only users
- Customers with cognitive disabilities
- Customers using speech input
- Customers using screen magnification
- Forms should reduce effort rather than increase it.


## Customer Goal

The customer should always understand:

- What task they are completing
- What information is required
- Why it is required
- Whether information is valid
- How to recover from errors
- How to continue
- without relying solely on visual cues.


## Poor Implementation

```html
<form>

    <input
        type="text"
        placeholder="Name"
    >

    <input
        type="email"
        placeholder="Email"
    >

    <button>
        Continue
    </button>

</form>
```
Problems:

- No heading
- No instructions
- Placeholders used as labels
- No grouping
- No context
- No validation relationship

## Preferred Implementation


**Example maturity: host-integrated example.** Validate and save the contact details before continuing to delivery.

```html
<form action="/checkout/contact" method="post">

    <h1>
        Customer Details
    </h1>

    <p>
        Enter your contact details so we can
        provide updates about your order.
    </p>

    <fieldset>

        <legend>
            Contact Information
        </legend>

        <label for="name">
            Full Name
        </label>

        <input
            id="name"
            name="name"
            autocomplete="name"
            type="text"
        >

        <label for="email">
            Email Address
        </label>

        <input
            id="email"
            name="email"
            autocomplete="email"
            type="email"
        >

    </fieldset>

    <button type="submit">
        Continue to Delivery
    </button>

</form>
```
Benefits:

- Clear purpose
- Clear grouping
- Explicit labels
- Predictable progression

## Reference Implementation

### Sign-in form

This host-integrated example sends named values to the host’s HTTPS sign-in endpoint. The host must implement the route and its session and request protections, validate on the server, and return a usable error or success state. Use [Authentication Standards](Section%206%3A%20Authentication%20Standards.md) for credential and recovery behaviour.

```html
<form action="/sign-in" method="post">
  <label for="sign-in-email">Email address</label>
  <input id="sign-in-email" name="email" type="email" autocomplete="username" required>
  <label for="sign-in-password">Password</label>
  <input id="sign-in-password" name="password" type="password" autocomplete="current-password" required>
  <button type="submit">Sign in</button>
</form>
```

Delivery Address Form

Host-integrated fragment. The host validates and retains delivery details across checkout steps.

```html
<form action="/checkout/delivery" method="post">

    <h1>
        Delivery Address
    </h1>

    <fieldset>

        <legend>
            Address Details
        </legend>

        <label for="address-1">
            Address Line 1
        </label>

        <input
            id="address-1"
            name="address-line1"
            autocomplete="shipping address-line1"
            type="text"
        >

        <label for="city">
            Town or City
        </label>

        <input
            id="city"
            name="city"
            autocomplete="shipping address-level2"
            type="text"
        >

        <label for="postcode">
            Postcode
        </label>

        <input
            id="postcode"
            name="postcode"
            autocomplete="shipping postal-code"
            type="text"
        >

    </fieldset>

</form>
```
Checkout Form

Structural sketch. Replace the omitted controls with named values and implement validation and order review before use.

```html
<form action="/checkout/review" method="post">

    <h1>
        Checkout
    </h1>

    <fieldset>

        <legend>
            Customer Details
        </legend>

        ...
    </fieldset>

    <fieldset>

        <legend>
            Delivery Address
        </legend>

        ...
    </fieldset>

    <fieldset>

        <legend>
            Delivery Method
        </legend>

        ...
    </fieldset>

    <fieldset>

        <legend>
            Payment Method
        </legend>

        ...
    </fieldset>

    <button type="submit">
        Review Order
    </button>

</form>
```
Card Payment Fields
```html
<fieldset>

    <legend>
        Card Details
    </legend>

    <label for="card-name">
        Name on Card
    </label>

    <input
        id="card-name"
        type="text"
        autocomplete="cc-name"
    >

    <label for="card-number">
        Card Number
    </label>

    <input
        id="card-number"
        type="text"
        autocomplete="cc-number"
        inputmode="numeric"
    >

    <label for="card-expiry">
        Expiry Date
    </label>

    <input
        id="card-expiry"
        type="text"
        autocomplete="cc-exp"
    >

    <label for="security-code">
        Security Code
    </label>

    <input
        id="security-code"
        type="text"
        autocomplete="cc-csc"
        inputmode="numeric"
    >

</fieldset>
```
Mobile Checkout Pattern
Recommended progression:

1. Customer Details

2. Delivery

3. Payment

4. Review Order

5. Confirmation
Pages should remain task-focused.

Avoid presenting a large checkout form on a single mobile screen.


## Dynamic Behaviour Example


### Customer Action

The customer submits an invalid postcode.


### System Behaviour

Validation message appears.

Form structure remains stable.

HTML
```html
<p
    id="postcode-error"
>

</p>
```
JavaScript
```js
postcodeError.textContent =
    'Enter a valid postcode, for example M1 1AA.';
```

### Expected Outcome

Customer understands:

- Which field is invalid
- Why it is invalid
- How to correct it

### Expected Announcement

Enter a valid postcode, for example M1 1AA.


## Live Region Example

Validation failures require immediate awareness.

HTML
```html
<div
    id="validation-status"
    role="alert"
>

</div>
```
JavaScript
```js
validationStatus.textContent =
    'Enter a valid postcode, for example M1 1AA.';
```

### Expected Announcement

Enter a valid postcode, for example M1 1AA.

Successful Submission Example
HTML

```html
<div
    id="form-status"
    role="status"
>

</div>
```
JavaScript

```js
formStatus.textContent =
    'Delivery details saved.';
```
Expected announcement:

Delivery details saved.


## Screen Reader Experience


### Entry

Expected announcement:

Checkout. Heading level 1.


### Navigation

Expected announcement:

Customer Details. Group.

Delivery Address. Group.

Delivery Method. Group.

Payment Method. Group.


### Interaction

Expected announcement:

Email Address. Edit text.

Postcode. Edit text.

Credit or Debit Card. Radio button.


### Success

Expected announcement:

Delivery details saved.

Payment details accepted.


### Error

Expected announcement:

Enter a valid postcode.


### Recovery

Expected announcement:

Enter a valid postcode, for example M1 1AA.


## Comparable experience across interaction modes

Visual presentation may provide:

- Layout
- Grouped sections
- Visual validation
- Visual confirmation
- Progressive disclosure
Screen reader customers should receive equivalent information through:

- Labels
- Fieldsets
- Legends
- Validation announcements
- Status announcements
- The mechanism differs.

The customer outcome should not.

Form Sequencing Standard
Retail forms SHOULD follow:

Heading

Introduction

Group

Field

Hint

Validation

Action

Confirmation
This sequence mirrors customer expectations.


## Acceptance Criteria

Pass if:

- All controls have labels.
- Related controls grouped.
- Form purpose explained.
- Validation communicated.
- Errors support recovery.
- Success communicated.
- Dynamic updates announced.
- Keyboard interaction works.
- Screen reader interaction works.
Fail if:

- Placeholders act as labels.
- Validation is visual only.
- Fields are ungrouped.
- Success is silent.
- Payment actions unclear.

## Common Anti-Patterns

Placeholder-as-Label
```html
<input
    placeholder="Email"
>
```
Visual-Only Validation
```html
<input class="error">
```
without textual explanation.

Silent Success States
Form completes with no confirmation.

Generic Button Labels
```html
<button>
    Continue
</button>
```
Preferred:

```html
<button>
    Continue to Delivery
</button>
```
Single-Page Mobile Checkout
Presenting all checkout tasks on one long scrolling page.


## Testing Procedure


### Keyboard Test

Verify:

- All controls reachable.
- Grouping understandable.
- Form submission possible.

### Screen Reader Test

Verify:

- Labels announced.
- Legends announced.
- Validation announced.
- Success announced.

### Mobile Screen Reader Test

Verify:

- Logical progression.
- Appropriate mobile keyboards.
- Task-by-task flow maintained.
- Payment methods distinguishable.

### Retail Scenario Test

Sign in.
Enter invalid email.
Recover.
Enter address.
Enter invalid postcode.
Recover.
Complete payment.
Submit checkout.
Pass if:

- Errors identified.
- Recovery supported.
- Customer remains oriented.
- Confirmation communicated.

## WCAG 2.2 Mapping

Supports:

- 1.3.1 Info and Relationships
- 2.4.6 Headings and Labels
- 3.3.1 Error Identification
- 3.3.2 Labels or Instructions
- 3.3.3 Error Suggestion
- 3.3.4 Error Prevention
- 3.3.7 Redundant Entry
- 3.3.8 Accessible Authentication
- 4.1.2 Name, Role, Value

## BBC Screen Reader UX Mapping

Supports:

- Content Order
- Announced Content
- Dynamic Updates
- Focus Behaviour
- State Changes
- Recovery Design
- UX Improvements

## Relationship to Later Sections

This section establishes the form architecture used throughout:

- Section 5: Validation Standards
- Section 6: Authentication Standards
- Section 7: Focus Management Standards
- Section 8: Announcement and Live Region Standards
- Section 15: Basket Standards
- Section 16: Delivery Selection Standards
- Section 18: Checkout Flow Standards
- Section 19: Payment Standards
- Section 20: Order Confirmation Standards
All subsequent form-based implementations assume compliance with the requirements defined in this section.
