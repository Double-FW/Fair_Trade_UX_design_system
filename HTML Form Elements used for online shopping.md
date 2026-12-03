# HTML form elements used for online shopping

Use these controls with the [Form Architecture Standards](Section%204%3A%20Form%20Architecture%20Standards.md), [Validation Standards](Section%205%3A%20Validation%20Standards.md) and [Payment Standards](Section%2019%3A%20Payment%20Standards.md).

| Element or technique | Retail use and implementation notes |
|---|---|
| `<form>` | Wrap a distinct submission. Set the host action and method. Search commonly uses GET with a named query. Credential and purchase actions use a host POST endpoint over HTTPS. |
| `<label>` | Give each field a visible label. Match `for` to a unique input ID and use a separate `name` for submitted values. |
| `<fieldset>` and `<legend>` | Group related choices under an understandable name. Use radios with a shared `name` and distinct `value` attributes for mutually exclusive choices. |
| `search`, `email`, `password`, `tel` and `text` inputs | Use the type that describes the data. Use `tel` for phone numbers. Card identifiers and codes are text, with appropriate input mode and autofill in approved payment-provider examples. Use `number` for quantities when a spinbutton is suitable. |
| Hidden inputs | Use only for legitimate non-UI values the host validates. Keep session credentials and authoritative prices out of hidden form fields. |
| `<input type="checkbox">` | Use for independent choices such as an opt-in or an availability filter. Send explicit values and handle unchecked states. |
| `<select>` and `<option>` | Use for labelled sort, variant or location choices. Provide stable, distinct option values. |
| `<datalist>` | Use only if the supported browser and assistive technology combinations can discover and use suggestions. Keep direct text entry and submission available. |
| `<textarea>` | Use a labelled field for optional substitution or delivery instructions. |
| Submit, button and reset | Give each button an explicit type. A native reset restores initial form values. Use a separate `type="button"` action for Clear all filters so its visible selections, applied filter state and results update together. |
| `<output>` and status | Use output for a meaningful calculation result. Provide one visible and programmatically available status when a significant result changes in place. |

Check the submitted values as well as the rendered labels. Verify keyboard use, accessible names and states, errors and recovery, and whether the customer can complete the intended task with their settings.
