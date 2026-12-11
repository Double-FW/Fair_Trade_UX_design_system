# Section 6: Authentication Standards

For platform-specific checks on these examples, see [web, iOS and Android pattern tests](Platform_Testing.md).

## Purpose

Authentication enables customers to:

- Access their accounts
- Manage personal information
- View order history
- Store delivery addresses
- Store payment methods
- Track orders
- Access loyalty programmes
- Complete purchases securely
- Authentication is one of the highest-risk areas for accessibility failures.

Poor authentication experiences can prevent customers from accessing services entirely.

This section establishes implementation standards for accessible authentication in retail environments.

The objective is:

Secure authentication with the lowest reasonable cognitive burden.

Authentication should verify identity.

It should not create unnecessary barriers.


## Related Design Guide Phases

This section directly supports:

- [Phase 15: Define Authentication Journeys](Designing%20Audio-First%20Retail%20Experiences.md#phase-15-define-authentication-journeys)
- [Phase 16: Accessible Authentication Strategy](Designing%20Audio-First%20Retail%20Experiences.md#phase-16-accessible-authentication-strategy)
- [Phase 18: Define Checkout Experiences](Designing%20Audio-First%20Retail%20Experiences.md#phase-18-define-checkout-experiences)
- [Phase 22: Define Order Confirmation](Designing%20Audio-First%20Retail%20Experiences.md#phase-22-define-order-confirmation)
- [Phase 19: Define Error Handling](Designing%20Audio-First%20Retail%20Experiences.md#phase-19-define-error-handling)
- [Phase 20: Define Retry Journeys](Designing%20Audio-First%20Retail%20Experiences.md#phase-20-define-retry-journeys)

## Related Customer Journeys

This section applies to:

- Sign In
- Registration
- Password Reset
- Multi-Factor Authentication
- One-Time Codes
- Passkeys
- Session Renewal
- Guest Checkout
- Account Recovery

## Requirement

Authentication MUST:

- Support independent completion
- Support assistive technologies
- Support password managers
- Support error recovery
- Provide accessible validation
- Provide status feedback
- Avoid unnecessary cognitive tests
Authentication MUST NOT rely solely on:

- Memory challenges
- Visual puzzles
- Timed cognitive tasks
- Security questions
Apply the requirements and permitted mechanisms of the applicable authentication criterion. See [WCAG 2.2 Accessible Authentication (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/accessible-authentication-minimum.html).


### Account access emails and recovery

For sign-in confirmation, verification links or one-time codes, password reset and account recovery messages, use [Double FW's email accessibility guidance](https://github.com/Double-FW/Accessible-Email-Design/blob/main/Email_Accessibility.md) alongside this section. Preserve the purpose, essential instructions, recipient context and a descriptive action in the delivered message. Explain any expiry and offer a usable route to request a replacement or get help. Do not expose passwords or one-time codes in logs or public evidence. Do not require email where the actual service supports an appropriate alternative; document any limitation.

Test the actual delivered HTML and plain-text versions where provided in supported email clients and with relevant assistive technology, then follow the link or code through the real reset, verification or recovery journey in an approved test environment. Check expired, invalid, reused and delayed messages and usable recovery. Template review alone does not establish delivery, accessibility or successful authentication.

## Rationale

Customers may experience:

- Memory impairments
- Cognitive disabilities
- Dyslexia
- Visual impairments
- Motor impairments
- Attention differences
- Authentication systems should minimise unnecessary effort while preserving security.

Difficulty authenticating often prevents customers from completing any retail task.


## Customer Goal

The customer should always understand:

- Why they are being asked to authenticate
- What information is required
- Whether authentication succeeded
- How to recover from failure
- What alternative authentication methods exist

## Poor Implementation

```html
<input
    type="text"
    placeholder="Username"
>
```

```html
<input
    type="password"
    placeholder="Password"
>
```

```html
<button>
    Login
</button>
```
Problems:

- Placeholders used as labels
- No context
- No recovery links
- No password manager guidance
- No validation relationship
### Sign-in reference implementation

Use the visible, named sign-in form below. The host implements the HTTPS POST endpoint, validates the request and returns errors using [Validation Standards](Section%205%3A%20Validation%20Standards.md). Keep credentials out of URLs. Reset and registration are separate routes. Permit password-manager autofill and pasting.

```html
<form action="/sign-in" method="post">
  <label for="sign-in-email">Email address</label>
  <input id="sign-in-email" name="email" type="email" autocomplete="username" required>
  <label for="sign-in-password">Password</label>
  <input id="sign-in-password" name="password" type="password" autocomplete="current-password" required>
  <button type="submit">Sign in</button>
</form>
```

Provide a usable password-reset route adjacent to sign-in. Test Enter from a credential field, the submit button, autofill, paste and error recovery.

### Show password

This standalone control example demonstrates the toggle. In a sign-in form, use the same input as the credential field and adapt the unique IDs. Keep the label stable and expose the state with `aria-pressed`.

```html
<label for="toggle-password">Password</label>
<input id="toggle-password" name="password" type="password" autocomplete="current-password">
<button id="password-visibility" type="button" aria-pressed="false">Show password</button>
<script>
  const visibility = document.querySelector('#password-visibility');
  const password = document.querySelector('#toggle-password');
  visibility.addEventListener('click', () => {
    const show = visibility.getAttribute('aria-pressed') === 'false';
    password.type = show ? 'text' : 'password';
    visibility.setAttribute('aria-pressed', String(show));
  });
</script>
```

Check that keyboard and pointer activation retain the entered value and focus, that the state matches what is displayed, and that the button never submits the form.

Passkey Authentication

The button below is a host integration point. Connect it to the service’s supported passkey flow. Handle cancellation, unsupported environments and failure without losing the original sign-in path. Offer a usable alternative that meets the applicable authentication requirements.

Passkeys SHOULD be offered where supported.

```html
<button type="button">
    Sign In with Passkey
</button>
```
Expected announcement:

Sign In with Passkey. Button.

Passkeys reduce reliance on memory and support accessible authentication.

One-Time Code Authentication
```html
<label for="verification-code">
    Verification Code
</label>
```

```html
<input
    id="verification-code"
    name="verification-code"
    inputmode="numeric"
    autocomplete="one-time-code"
>
```
Expected announcement:

Verification Code. Edit text.

Registration Example

Host-integrated form. Implement server validation and report the outcome without exposing account details.

```html
<form action="/register" method="post">

    <h1>
        Create Account
    </h1>

    <label for="email">
        Email Address
    </label>

    <input
        id="email"
        name="email"
        type="email"
        autocomplete="email"
    >

    <label for="password">
        Create Password
    </label>

    <input
        id="password"
        name="password"
        type="password"
        autocomplete="new-password"
    >

    <button type="submit">
        Create Account
    </button>

</form>
```
The purpose of the action should always be explicit.

Password Reset Example

Host-integrated form. Implement server validation and report the outcome without exposing account details.

```html
<form action="/reset-password" method="post">

    <h1>
        Reset Password
    </h1>

    <label for="email">
        Email Address
    </label>

    <input
        id="email"
        name="email"
        type="email"
        autocomplete="email"
    >

    <button type="submit">
        Send Password Reset Link
    </button>

</form>
```
Expected confirmation:

Password reset link sent.


## Dynamic Behaviour Example


### Customer Action

Submit sign-in form.


### System Behaviour

Authentication succeeds.

HTML
```html
<div
    id="signin-status"
    role="status"
>

</div>
```
JavaScript
```js
signinStatus.textContent =
    'Signed in successfully.';
```

### Expected Outcome

Customer understands:

- Authentication succeeded.
- Account access granted.
- Account features now available.

### Expected Announcement

Signed in successfully.


## Live Region Example

Authentication failures require immediate awareness.

HTML
```html
<div
    id="signin-error"
    role="alert"
>

</div>
```
JavaScript
```js
signinError.textContent =
    'Email address or password is incorrect.';
```

### Expected Announcement

Email address or password is incorrect.

Session Expiry Example
Customers should receive advance warning.

HTML
```html
<div
    id="session-warning"
    role="alert"
>

</div>
```
JavaScript
```js
sessionWarning.textContent =
    'Your session will expire in 2 minutes.';
```

### Expected Announcement

Your session will expire in 2 minutes.

Authentication Recovery Example
Sign-in failed.

Recovery should be obvious.

```html
<a href="/reset-password">
    Reset Password
</a>
```
```html
<a href="/help">
    Get Help Signing In
</a>
```
Customers should never encounter a dead end.


## Screen Reader Experience


### Entry

Expected announcement:

Sign In. Heading level 1.


### Navigation

Expected announcement:

Email Address. Edit text.

Password. Protected edit text.


### Interaction

Expected announcement:

Sign In. Button.


### Success

Expected announcement:

Signed in successfully.


### Error

Expected announcement:

Email address or password is incorrect.


### Recovery

Expected announcement:

Reset Password. Link.


## Comparable experience across interaction modes

Visual presentation may provide:

- Contextual instructions
- Visual status indicators
- Password visibility controls
- Error placement
- Recovery guidance
Screen reader customers should receive equivalent information through:

- Labels
- Status announcements
- Validation messages
- Recovery links
- Authentication feedback
- Accessible Authentication Standards
Authentication SHOULD:

- Support password managers
- Support passkeys
- Support one-time codes
- Support paste functionality
- Support autofill
Authentication SHOULD NOT require:

- Security questions
- Character counting tasks
- Memorisation challenges
- Puzzle solving
- unless absolutely necessary.

Multi-Factor Authentication Considerations
If MFA is required:

Customers should understand:

- Why verification is needed
- Where the code will be sent
- When it expires
- How to request another code
Example:

```html
<p>
    A six-digit verification code has
    been sent to your email address.
</p>
```

## Acceptance Criteria

Pass if:

- Labels provided.
- Password managers supported.
- Error recovery available.
- Passkeys supported where practical.
- Validation accessible.
- Status updates announced.
- Customers can recover from failures.
Fail if:

- Authentication relies on memory challenges.
- Recovery unavailable.
- Errors not announced.
- Password managers blocked.
- Session expiry silent.

## Common Anti-Patterns

Security Questions
What was your first teacher's name?
Character Position Questions
Enter the 3rd, 7th and 12th characters
of your password.
CAPTCHA Without Accessible Alternative
Silent Authentication Failure
Submitting credentials with no feedback.

Forced Registration
Preventing guest checkout without legitimate business need.

Automatic Session Expiry
Ending sessions without warning.


## Testing Procedure


### Keyboard Test

Verify:

- Complete authentication possible.
- Password visibility control usable.
- Recovery links reachable.

### Screen Reader Test

Verify:

- Labels announced.
- Password fields identified.
- Errors announced.
- Status updates announced.

### Mobile Screen Reader Test

Verify:

- Correct virtual keyboards appear.
- One-time codes usable.
- Passkeys accessible.
- Recovery process understandable.

### Retail Scenario Test

Sign in successfully.
Enter incorrect password.
Recover using reset password.
Use one-time code.
Complete account access.
Pass if:

- Authentication understandable.
- Recovery available.
- Announcements appropriate.
- Customers remain oriented.

## WCAG 2.2 Mapping

Supports:

- 1.3.1 Info and Relationships
- 2.4.6 Headings and Labels
- 3.3.1 Error Identification
- 3.3.2 Labels or Instructions
- 3.3.3 Error Suggestion
- 3.3.8 Accessible Authentication (Minimum)
- 3.3.9 Accessible Authentication (Enhanced)
- 4.1.2 Name, Role, Value

## BBC Screen Reader UX Mapping

Supports:

- Content Order
- Announced Content
- Dynamic Updates
- Recovery Design
- Error Handling
- State Changes
- Focus Behaviour

## Relationship to Later Sections

This section establishes the authentication model used throughout:

- Section 7: Focus Management Standards
- Section 8: Announcement and Live Region Standards
- Section 18: Checkout Flow Standards
- Section 19: Payment Standards
- Section 24: Session Management Standards
- All authentication journeys MUST comply with the requirements defined in this section.
