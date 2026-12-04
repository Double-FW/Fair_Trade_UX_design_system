# HTML form elements used for online shopping

For platform-specific checks on these examples, see [web, iOS and Android pattern tests](Platform_Testing.md).

This guide is a practical companion to the [Form Architecture Standards](Section%204%3A%20Form%20Architecture%20Standards.md), [Validation Standards](Section%205%3A%20Validation%20Standards.md) and [Payment Standards](Section%2019%3A%20Payment%20Standards.md). Use those sections for the design system's requirements and the wider retail journey. The examples below show common controls and their relationships; the host must supply the routes, validation, integrations and states described with each example.

## Choose the right element

| Element or technique | Retail use and implementation notes |
|---|---|
| `<form>` | Wrap a distinct submission. Set the host action and method. Search commonly uses GET with a named query. Credential and purchase actions use a host POST endpoint over HTTPS. The host also needs appropriate security, server-side validation and error handling. |
| `<label>` | Give each field a visible label. Match `for` to the unique `id` of the associated input, select or textarea. A label can also contain its control. A separate `name` identifies the submitted value; an `id` alone does not submit it. |
| `<fieldset>` and `<legend>` | Group related choices under an understandable name. Use radios with a shared `name` and distinct `value` attributes for mutually exclusive choices. |
| `search`, `email`, `password`, `tel` and `text` inputs | Use the type that describes the data. Use `tel` for phone numbers. Card identifiers and codes are text, with appropriate input mode and autofill in approved payment-provider examples. Use `number` for quantities when a spinbutton is suitable. |
| Hidden inputs | Use only for legitimate non-UI values the host validates. Keep session credentials and authoritative prices out of hidden form fields. |
| `<input type="checkbox">` | Use for independent choices such as an opt-in or an availability filter. Send explicit values and handle unchecked states; an unchecked checkbox is not submitted. |
| `<select>` and `<option>` | Use for labelled sort, variant or location choices. Provide stable, distinct option values. |
| `<datalist>` | Use only if the supported browser and assistive technology combinations can discover and use suggestions. Keep direct text entry and submission available. |
| `<textarea>` | Use a labelled field for optional substitution or delivery instructions. |
| Submit, button and reset | Give each button an explicit type. A native reset restores initial form values. Use a separate `type="button"` action for Clear all filters so its visible selections, applied filter state and results update together. |
| `<output>` and status | Use output for a meaningful calculation result. Provide one visible and programmatically available status when a significant result changes in place. See [Calculations and status updates](#calculations-and-status-updates). |

Check submitted values as well as rendered labels. Verify keyboard use, accessible names and states, errors and recovery, and whether the customer can complete the intended task with their settings.

## Labels, instructions and required fields

Keep the visible label available while the customer types; placeholder text is not a replacement. Place useful format hints near the field and associate them with `aria-describedby`. Explain what is required and why before submission; use the native `required` attribute where the field is required. Keep optional fields optional in both the interface and validation.

Use a suitable input type and `autocomplete` token for the information requested. For example, `email`, `name`, `shipping address-line1` and `shipping postal-code` can help customers reuse information. An `inputmode` value is a keyboard hint: it neither changes the data type nor validates input. Do not use a numeric-only input for postcodes in countries that use letters, or assume all telephone numbers use the same format.

Validate on the server even if the browser also validates. Give a useful, persistent error next to the affected field and link it programmatically. After a failed submission preserve other valid values, provide a way to reach each error, and remove the error and invalid state only when corrected. Follow the [validation guidance](Section%205%3A%20Validation%20Standards.md) for summaries, focus and announcements.

## Example: product search

**Customer action:** enter a product name and submit by button or Enter.

**Host-integrated example:** the host implements `/search`, reads `q`, returns matching results or a useful no-results state and retains the submitted query. GET places the query in the URL, so do not use this pattern for sensitive information.

```html
<form action="/search" method="get" role="search" aria-label="Products">
  <label for="product-search">Search products</label>
  <input id="product-search" name="q" type="search">
  <button type="submit">Search</button>
</form>
```

**Expected outcome:** the customer can find the search field, understand its purpose, submit the query and identify the matching results or a route to refine it. If results update in place, preserve focus and provide the meaningful result count through an appropriate status. Follow [Search Standards](Section%209%3A%20Search%20Standards.md).

**Check:** use the keyboard and supported screen readers; submit by both methods, check the query and results, and try a query with no matches.

## Example: choose a delivery method

**Customer action:** compare available choices and select one before continuing.

**Host-integrated example:** prices and times below are illustrative. The host supplies current options, confirms availability and the charge for the order, updates the total and preserves the selection when appropriate.

```html
<form action="/checkout/delivery" method="post">
  <fieldset>
    <legend>Delivery method</legend>
    <div>
      <input id="standard-delivery" name="delivery" type="radio" value="standard" required>
      <label for="standard-delivery">Standard delivery: £3, 3 to 5 days</label>
    </div>
    <div>
      <input id="express-delivery" name="delivery" type="radio" value="express">
      <label for="express-delivery">Express delivery: £6, next working day</label>
    </div>
  </fieldset>
  <button type="submit">Continue to order review</button>
</form>
```

**Expected outcome:** the group and each option, charge and selection are available visually and programmatically. Exactly one choice is submitted. If a choice becomes unavailable, explain this and allow another selection before payment; do not silently change the order total. Follow [Delivery Selection Standards](Section%2016%3A%20Delivery%20Selection%20Standards.md).

**Check:** navigate and change selection with the keyboard and supported assistive technology, submit each option and verify its value and resulting total. Test an unavailable option in the host.

## Example: delivery address and an error

**Customer action:** enter an address, correct a postcode error and continue.

**Host-integrated example:** this is a server-returned error state for a UK delivery address, using synthetic data. The host must implement `/checkout/delivery`, validate the address, safely retain and render entered values, and clear the error and `aria-invalid` when corrected. Adapt labels, formats and validation for the destination; this is not a worldwide address model.

```html
<form action="/checkout/delivery" method="post">
  <p>Both fields are required.</p>
  <div>
    <label for="address-line1">Address line 1 (required)</label>
    <input id="address-line1" name="address-line1" type="text"
      autocomplete="shipping address-line1" value="1 Example Street" required>
  </div>
  <div>
    <label for="postcode">Postcode (required)</label>
    <p id="postcode-hint">For example, M1 1AA.</p>
    <input id="postcode" name="postcode" type="text"
      autocomplete="shipping postal-code" value="M1"
      aria-invalid="true" aria-describedby="postcode-hint postcode-error" required>
    <p id="postcode-error">Enter a complete postcode, for example M1 1AA.</p>
  </div>
  <button type="submit">Continue to delivery options</button>
</form>
```

**Expected outcome:** the customer can identify the field, its hint and the error without relying on colour. The valid address line remains available. Correcting the postcode and resubmitting leads to the next appropriate step. A full-page response also needs a clear route to errors, such as the focused error summary described in [Validation Standards](Section%205%3A%20Validation%20Standards.md); the fragment above does not implement that summary.

**Check:** submit missing and invalid values in the host, use the summary and field associations to find the problem, correct it and confirm the error and invalid state clear. Repeat with keyboard and supported screen readers. Confirm retained data and the server response do not expose other customers' information.

## Payment and authentication controls

Use the approved payment provider's supported fields and test environment. Follow [Payment Standards](Section%2019%3A%20Payment%20Standards.md) for card details, provider verification, success, decline and an unknown result. Card numbers and security codes are identifiers, not quantities. Use provider-supported text fields and appropriate autofill and keyboard hints; do not collect or submit real card data in examples or test evidence.

For sign-in, use the appropriate `username` and `current-password` autofill tokens, and `new-password` when creating a password. Support paste and password managers. See [Authentication Standards](Section%206%3A%20Authentication%20Standards.md).

## Calculations and status updates

Use `<output>` for a meaningful calculation result where appropriate. A customer must be able to find and understand the result visually and through assistive technology. For an update elsewhere on the page, a persistent `role="status"` region can communicate a meaningful, non-urgent result without moving focus. Keep the visible and programmatic message consistent, and avoid announcing the same update through both an output and a separate live region. Check the actual browser and assistive technology combinations; announcements can vary.

For example, when a delivery choice changes, update the displayed delivery charge and order total from the confirmed order state. If that is an in-place change that needs a status, communicate the relevant change once. Do not announce a successful payment before the provider and order records confirm it. See [Announcement and Live Region Standards](Section%208%3A%20Announcement%20and%20Live%20Region%20Standards.md).

## Verify the complete journey

Use a representative host build, synthetic data and the agreed browser, device and assistive technology support matrix. Record the build, configuration, expected result and observation. A code example or an automated scan alone cannot establish that the experience works.

| Outcome | What to check | Outcome-led QA matrix |
|---|---|---|
| Understand and complete the form | Find its purpose, labels, required fields and instructions. Use keyboard, touch, supported speech input and desktop and mobile screen readers. Submit by the available methods. | [Form architecture: FTQA-04-01 to FTQA-04-04](Fair_Trade_Outcome_Led_QA_Matrix.md#section-4-form-architecture-standards) |
| Recover from errors | Submit multiple errors, find and correct them, verify field relationships and preserved data, and complete the task. | [Validation: FTQA-05-01 to FTQA-05-04](Fair_Trade_Outcome_Led_QA_Matrix.md#section-5-validation-standards) |
| Search and refine | Submit a search, inspect the result count and try a no-results query. | [Search: FTQA-09-01 to FTQA-09-04](Fair_Trade_Outcome_Led_QA_Matrix.md#section-9-search-standards) |
| Choose delivery and review | Compare available options and costs, verify the submitted choice and test an unavailable option. | [Delivery: FTQA-16-01 to FTQA-16-04](Fair_Trade_Outcome_Led_QA_Matrix.md#section-16-delivery-selection-standards) |
| Complete or recover payment | Use provider test mode for success, decline and lost response; check the original attempt before allowing a new one. | [Payment: FTQA-19-01 to FTQA-19-04](Fair_Trade_Outcome_Led_QA_Matrix.md#section-19-payment-standards) |

Include disabled and neurodivergent customers in appropriately consented research to evaluate understanding, effort, confidence and task completion. Record the method, missing perspectives and findings separately from technical test results. Follow the matrix's ethics and participation guidance.

## Sources

- [HTML Living Standard: forms and labels](https://html.spec.whatwg.org/multipage/forms.html)
- [HTML Living Standard: input element](https://html.spec.whatwg.org/multipage/input.html)
- [HTML Living Standard: autofill](https://html.spec.whatwg.org/multipage/form-control-infrastructure.html#autofill)
- [W3C: form instructions](https://www.w3.org/WAI/tutorials/forms/instructions/)
- [W3C: validating input](https://www.w3.org/WAI/tutorials/forms/validation/)
- [W3C: user notifications](https://www.w3.org/WAI/tutorials/forms/notifications/)
- [ARIA in HTML](https://www.w3.org/TR/html-aria/)
