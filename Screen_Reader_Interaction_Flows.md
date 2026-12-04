# Screen reader interaction flows

These flows show how a customer, interface and service state interact throughout an online shopping journey. They help designers, implementation agents and testers connect actions, branches, feedback, focus and recovery. They do not prescribe exact spoken words or imply that a screen reader was tested.

Use the [24-phase audio-first design guide](Designing%20Audio-First%20Retail%20Experiences.md) to design the experience, the linked numbered standards for detailed requirements, the [POUR+S interaction matrix](POURS-interaction-acceptance.md) for acceptance outcomes and the [outcome-led QA matrix](Fair_Trade_Outcome_Led_QA_Matrix.md) for scenarios, checks and research. Follow the [worked guest journey](worked-guest-shopping-journey.md) for an end-to-end example. If a flow and a detailed standard appear to disagree, record the difference for review; do not silently weaken a requirement.

## How to use the flows

1. Record the customer goal, host and journey variant, starting state, source revision and supported input and assistive technology combinations. Distinguish desktop web, mobile web and native applications.
2. Select the relevant flow and follow each applicable branch. Read the text and referenced sections as well as the diagram. Each diagram is a summary; the text provides the same essential decisions for readers and agents without Mermaid rendering.
3. For every transition specify the current state, customer action or system event, next state, visible and programmatic information, focus, preserved data and safe recovery. Include pending, failed, cancelled and unavailable states where applicable.
4. Select the FT and FTQA references listed for the flow. Record expected and observed results separately for each actual build and configuration. Use [platform-specific tests](Platform_Testing.md), [screen reader scripts](Section%2026%3A%20Screen%20Reader%20Test%20Scripts.md), keyboard checks and research with disabled and neurodivergent people as appropriate.
5. Record any missing service behaviour, integration, platform support or evidence as an open item. A diagram, static check or generated script is not a test result or a conformance claim.

**Interpretation:** Text such as “communicate” means that relevant information is visible and programmatically available, with an appropriate announcement or focus change when needed. Do not announce every change or force focus for routine updates. Screen readers and platforms may express equivalent meaning in different words. A full navigation, a partial update and a native screen transition need different host-appropriate handling. Keyboard focus, screen reader reading position and accessibility focus can differ; observe each where relevant. A native mobile implementation uses platform semantics and navigation, not web-specific landmarks or ARIA as a substitute.

## 1. Page entry and orientation

```mermaid
flowchart TD
    A["Enter a page or screen"] --> B["Identify purpose and location"]
    B --> C["Navigate content and controls"]
    C --> D{"Next action?"}
    D -->|"Open destination"| E["Enter new context"]
    D -->|"Return"| F["Restore useful context"]
```

| Aspect | Requirement for the interaction |
|---|---|
| Goal and start | Find the task, understand the page or screen and choose where to go next. The customer may arrive from outside the shop, a previous step or Back. |
| Sequence and branches | Expose the page title and heading or native screen identity, logical reading order, grouping and navigation. On web, make meaningful landmarks and bypass links available where applicable. Follow a link into the destination; on return restore the relevant context where supported. |
| Feedback and focus | A full navigation or new screen needs orientation to the new context. A partial update normally preserves the current focus. Ensure visible focus, reading order and accessibility navigation remain coherent; avoid forcing focus simply because content changed. |
| Recovery and evidence | Check skip or equivalent navigation, headings, links, Back and focus at zoom and with supported screen readers. Compare location and next action across modes. |
| References | [Page architecture](Section%203%3A%20Semantic%20Page%20Architecture.md), [focus](Section%207%3A%20Focus%20Management%20Standards.md); POUR+S **FT-01**; [QA sections 1–3 and 7](Fair_Trade_Outcome_Led_QA_Matrix.md#section-3-semantic-page-architecture). |

## 2. Search and discovery

```mermaid
flowchart TD
    A["Enter a search"] --> B{"Use a suggestion?"}
    B -->|"Yes"| C["Select suggestion"]
    B -->|"No"| D["Submit original query"]
    C --> E{"Result state"}
    D --> E
    E -->|"Matches"| F["Explore results"]
    E -->|"None or failure"| G["Refine or retry"]
```

| Aspect | Requirement for the interaction |
|---|---|
| Goal and start | Find a relevant product from a named search field with a visible submission action. |
| Sequence and branches | Enter or revise a query; choose a suggestion if offered, or bypass it and submit the original. Indicate completion and relevant result count. No results offer refinement or browsing; a failed search offers a safe retry. Do not present stale results as current. |
| Feedback and focus | Make the search purpose, suggestions and results discoverable. Keep focus in context during an in-place update; orient the person to a new page after full navigation. Provide meaningful status without repeated or competing announcements. |
| Recovery and evidence | Test keyboard, touch and supported screen readers, including suggestions, original query, zero results, failure and Back. Preserve the query and appropriate discovery state. |
| References | [Search](Section%209%3A%20Search%20Standards.md), [loading](Section%2021%3A%20Loading%20State%20Standards.md); **FT-06, FT-15**; [QA search](Fair_Trade_Outcome_Led_QA_Matrix.md#section-9-search-standards). |

## 3. Filters and sorting

```mermaid
flowchart TD
    A["Inspect choices and applied state"] --> B{"Change method"}
    B -->|"Immediate"| C["Apply choice"]
    B -->|"Modal"| D["Edit draft choices"]
    D -->|"Apply"| C
    D -->|"Cancel or dismiss"| E["Retain applied choices"]
    C --> F{"Update result"}
    F -->|"Success"| G["Show applied state and results"]
    F -->|"Failure or none"| H["Explain and offer recovery"]
```

| Aspect | Requirement for the interaction |
|---|---|
| Goal and start | Narrow or order results while understanding the currently applied choices. |
| Sequence and branches | Identify each group, choice, state and current sort. Apply an immediate change, or edit a draft in a modal and choose Apply or Cancel. Cancelling leaves the previous applied state intact. A failed update must not pretend the requested choice succeeded. Offer remove and clear actions where supported. |
| Feedback and focus | A modal has a clear name, receives focus, keeps background content unavailable while open and returns focus to the opener or a logical fallback on close. A non-modal drawer has a different model. For in-place results, preserve context and communicate the actual applied choice and result count. |
| Recovery and evidence | Test change, clear, cancel, Escape or supported dismiss, no results and failed update; compare submitted values, visible state and result. |
| References | [Filters](Section%2010%3A%20Filter%20Standards.md), [sort](Section%2011%3A%20Sort%20Standards.md), [focus](Section%207%3A%20Focus%20Management%20Standards.md); **FT-07, FT-08**; [QA filters](Fair_Trade_Outcome_Led_QA_Matrix.md#section-10-filter-standards). |

## 4. Results pages, load more and return

```mermaid
flowchart TD
    A["Review current result range"] --> B{"Continue how?"}
    B -->|"New page"| C["Navigate to result page"]
    B -->|"Load more"| D["Append results"]
    B -->|"Open item"| E["Inspect product"]
    E --> F["Return to results"]
```

| Aspect | Requirement for the interaction |
|---|---|
| Goal and start | Continue comparing results without losing the query, applied settings or useful position. |
| Sequence and branches | Distinguish navigating to a new page from appending items. Show the current range or page, any loading or failure, and an end state when no more items remain. Opening a product and returning should restore query, filter, sort and position where possible. |
| Feedback and focus | Orient the customer after full page navigation. For appended results retain the initiating context, communicate a useful update and keep new items discoverable. A screen reader user must be able to find the new items without a forced jump. |
| Recovery and evidence | Test next and previous, load more, end of results, failed load, product entry and Back. Check range, actual data and retained state. |
| References | [Pagination](Section%2012%3A%20Pagination%20Standards.md), [listings](Section%2013%3A%20Product%20Listing%20Standards.md); **FT-09**; [QA pagination](Fair_Trade_Outcome_Led_QA_Matrix.md#section-12-pagination-standards). |

## 5. Product, variant and basket

```mermaid
flowchart TD
    A["Explore product information"] --> B["Choose available variant and quantity"]
    B --> C{"Add result"}
    C -->|"Accepted"| D["Confirm actual basket line"]
    C -->|"Unavailable or failed"| E["Explain and offer alternatives"]
    D --> F["Review or change basket"]
    F --> G["Confirm change and retain context"]
```

| Aspect | Requirement for the interaction |
|---|---|
| Goal and start | Understand product identity, price, relevant image information and availability; choose the intended variant and quantity. |
| Sequence and branches | Expose the product and options distinctly. Update price and availability when the variant changes. Submit the actual variant and quantity; report the item accepted or explain a failure or unavailable choice. In the basket, change quantity, remove or save the correct line and update totals. |
| Feedback and focus | Make names, groups, selected states, costs and actions available. Announce meaningful confirmed changes without taking focus. If the focused item is removed, place focus at a logical surviving control or summary and explain the result. |
| Recovery and evidence | Check repeated similar products, distinct option values, rejected add, unavailable item, removal, recovery and accurate totals. Do not infer a successful basket change from activation alone. |
| References | [Product listings](Section%2013%3A%20Product%20Listing%20Standards.md), [product detail](Section%2014%3A%20Product%20Detail%20Standards.md), [basket](Section%2015%3A%20Basket%20Standards.md); **FT-10, FT-11**; [QA basket](Fair_Trade_Outcome_Led_QA_Matrix.md#section-15-basket-standards). |

## 6. Form entry and validation recovery

```mermaid
flowchart TD
    A["Understand form purpose"] --> B["Enter and review information"]
    B --> C{"Submit result"}
    C -->|"Valid"| D["Continue or confirm"]
    C -->|"Errors"| E["Find and understand errors"]
    E --> F["Correct fields and resubmit"]
    F --> C
```

| Aspect | Requirement for the interaction |
|---|---|
| Goal and start | Enter required information without guessing what is needed or losing completed work. |
| Sequence and branches | Provide persistent labels, required indicators, instructions and meaningful groups. On submission distinguish a valid result from field errors. Identify each error and how to correct it, retain unrelated valid entries and allow another submission. |
| Feedback and focus | Associate hints and errors with the relevant control and expose invalid state when applicable. For multiple errors provide a discoverable summary with links where appropriate; move focus to the visible summary after a failed submission when that is the chosen approach. Avoid duplicate assertive feedback. |
| Recovery and evidence | Test empty and malformed values together, summary links, individual corrections, resubmission and preserved data. Validate with both the client and the host as applicable. |
| References | [Form architecture](Section%204%3A%20Form%20Architecture%20Standards.md), [validation](Section%205%3A%20Validation%20Standards.md), [form elements](HTML%20Form%20Elements%20used%20for%20online%20shopping.md); **FT-02, FT-03**; [QA validation](Fair_Trade_Outcome_Led_QA_Matrix.md#section-5-validation-standards). |

## 7. Sign-in, verification and return

```mermaid
flowchart TD
    A["Choose sign-in or supported alternative"] --> B{"Authentication result"}
    B -->|"Success"| C["Return to task"]
    B -->|"Error"| D["Explain and support correction"]
    B -->|"Further verification"| E["Complete or cancel challenge"]
    E --> F{"Challenge result"}
    F -->|"Success"| C
    F -->|"Failure or expiry"| G["Recover or choose alternative"]
```

| Aspect | Requirement for the interaction |
|---|---|
| Goal and start | Access the service or continue the checkout without unnecessary memory, disclosure or loss of context. |
| Sequence and branches | Use labelled fields and supported autofill, paste and password managers. Offer an available recovery or alternative route. Where extra verification is required, explain it, support direct entry or paste, expiry, resend, cancellation and return where available. |
| Feedback and focus | Expose meaningful control names and states, including password visibility. Show error or success that matches the actual session. On a provider handoff or return identify the new context and next action using host-appropriate focus and feedback. |
| Recovery and evidence | Test failed credentials, password reset, supported passkey or alternative, expired code, cancellation and provider return. Do not expose another person's account information. |
| References | [Authentication](Section%206%3A%20Authentication%20Standards.md), [provider verification](Section%2019%3A%20Payment%20Standards.md#provider-verification-and-return); **FT-04, FT-05**; [QA authentication](Fair_Trade_Outcome_Led_QA_Matrix.md#section-6-authentication-standards). |

## 8. Delivery, review and commitment

```mermaid
flowchart TD
    A["Select delivery or collection"] --> B{"Choice still available?"}
    B -->|"Yes"| C["Review items and total"]
    B -->|"No"| D["Choose an alternative"]
    D --> C
    C --> E{"Customer decision"}
    E -->|"Edit"| F["Change details and return to review"]
    E -->|"Commit"| G["Submit order and payment"]
    F --> C
```

| Aspect | Requirement for the interaction |
|---|---|
| Goal and start | Choose an available delivery or collection method, understand its cost and timing, and decide whether to purchase. |
| Sequence and branches | Expose options and selected state. Recheck eligibility if the basket, address or slot changes. If an option expires, explain the change, retain unaffected details and offer a replacement. Show the updated charge and total at review. Allow edits and return to the updated review before commitment. |
| Feedback and focus | Make progress, amounts and the consequence of the final action clear in text and programmatically. Orient the person to each actual step without announcing a payment as complete merely because a method was selected. |
| Recovery and evidence | Test expired slots, changed charges, editing, return to review and an explicit place-order action. Verify displayed and submitted order data match. |
| References | [Delivery](Section%2016%3A%20Delivery%20Selection%20Standards.md), [order summary](Section%2017%3A%20Order%20Summary%20Standards.md), [checkout](Section%2018%3A%20Checkout%20Flow%20Standards.md); **FT-12, FT-13**; [QA checkout](Fair_Trade_Outcome_Led_QA_Matrix.md#section-18-checkout-flow-standards). |

## 9. Payment result and safe recovery

```mermaid
flowchart TD
    A["Submit payment once"] --> B["Show processing or verification"]
    B --> C{"Recorded outcome"}
    C -->|"Unknown or pending"| D["Check status or contact support"]
    C -->|"Confirmed decline"| E["Offer safe recovery"]
    C -->|"Payment accepted"| F{"Order confirmed?"}
    F -->|"Not yet"| G["Explain pending order"]
    F -->|"Yes"| H["Show confirmation and reference"]
    D --> C
```

| Aspect | Requirement for the interaction |
|---|---|
| Goal and start | Know whether a purchase has completed and what action is safe after submitting payment. |
| Sequence and branches | Keep the attempt reference through processing, verification, return and interruption. While the outcome is unknown or pending, provide status checking and support without inviting or starting a new payment. For a confirmed decline, offer retry or another eligible method only when a new attempt is safe. Payment accepted with order creation pending is not yet order confirmation. Show confirmation only when the order is recorded and confirmed. |
| Feedback and focus | Present the actual payment and order states visually and programmatically. Explain what the customer can do next; orient after provider transitions. Prevent unintended duplicate orders or payments in the integration as well as the interface. |
| Recovery and evidence | Simulate success, decline, challenge, lost response, refresh and provider return using test mode. Compare the displayed state and reference with payment and order records. Check that unresolved attempts do not create duplicate charges. |
| References | [Payment](Section%2019%3A%20Payment%20Standards.md#payment-and-order-outcomes), [retry](Section%2023%3A%20Retry%20Standards.md), [confirmation](Section%2020%3A%20Order%20Confirmation%20Standards.md); **FT-14**; [QA payment](Fair_Trade_Outcome_Led_QA_Matrix.md#section-19-payment-standards). |

## 10. Loading, status and focus decisions

```mermaid
flowchart TD
    A["A change or wait occurs"] --> B{"Context changed?"}
    B -->|"New page or screen"| C["Orient to new context"]
    B -->|"In-place update"| D{"Meaningful result or failure?"}
    D -->|"Yes"| E["Communicate result in context"]
    D -->|"No"| F["Keep task and focus stable"]
```

| Aspect | Requirement for the interaction |
|---|---|
| Goal and start | Understand progress and results without being interrupted or left uncertain. |
| Sequence and branches | Distinguish a full navigation, a modal, an in-place update, a wait and a consequential error. Give visible and programmatic feedback that reflects the actual state. Persistent status information should remain discoverable; provide an appropriate safe action when a wait or failure requires one. |
| Feedback and focus | Keep focus on the current control for routine in-place updates where it remains usable. Use an appropriate existing status mechanism for important changes. Do not put the whole interface into a live region, announce every increment, or simultaneously move focus and repeat the same assertive message. Modal and full-navigation transitions require their own focus handling. |
| Recovery and evidence | Test slow responses, repeated changes, failure, supported status or retry and page transitions. Observe visible feedback and actual screen reader behaviour across supported combinations. |
| References | [Focus](Section%207%3A%20Focus%20Management%20Standards.md), [announcements](Section%208%3A%20Announcement%20and%20Live%20Region%20Standards.md), [loading](Section%2021%3A%20Loading%20State%20Standards.md); **FT-01, FT-08, FT-15**; [QA announcements](Fair_Trade_Outcome_Led_QA_Matrix.md#section-8-announcement-and-live-region-standards). |

## 11. Timeout, interruption and resume

```mermaid
flowchart TD
    A["Customer is working"] --> B{"Session state"}
    B -->|"Warning"| C["Explain time and available extension"]
    C -->|"Extend"| A
    B -->|"Expired or interrupted"| D["Explain what happened"]
    D --> E["Re-authenticate or recover"]
    E --> F["Review restored state and continue"]
```

| Aspect | Requirement for the interaction |
|---|---|
| Goal and start | Continue a task after a pause, expiry or renewed authentication with as little avoidable lost work as possible. |
| Sequence and branches | Give an understandable warning and offer extension where applicable. After expiry or interruption, explain what expired, what was retained and what must be reviewed. Re-authenticate where needed. Recheck delivery, prices and payment attempt status before continuing. |
| Feedback and focus | Make warnings, controls, recovered data and changed state visible and programmatically available. Use focus and announcements appropriate to the urgency and transition; do not hide the remaining recovery route. |
| Recovery and evidence | Test extension, timeout, refresh, re-entry, unavailable slot and interruption during payment. Do not invite a new payment while the prior attempt remains unresolved. |
| References | [Session management](Section%2024%3A%20Session%20Management%20Standards.md), [payment](Section%2019%3A%20Payment%20Standards.md), [retry](Section%2023%3A%20Retry%20Standards.md); **FT-16, FT-14**; [QA sessions](Fair_Trade_Outcome_Led_QA_Matrix.md#section-24-session-management-standards). |

## 12. Confirmation, guest lookup and after-sales

```mermaid
flowchart TD
    A["Receive confirmed order"] --> B["Find reference and next steps"]
    B --> C{"Later customer need"}
    C -->|"Track or retrieve"| D["Find order or use guest lookup"]
    C -->|"Return or complaint"| E["Request help or start process"]
    D --> F["See actual status and recovery"]
    E --> F
```

| Aspect | Requirement for the interaction |
|---|---|
| Goal and start | Find proof of a confirmed order, follow delivery or resolve an after-sales issue using an accessible route. |
| Sequence and branches | Show the order reference, confirmed order and payment states, delivery details and next actions. Support a usable guest lookup without forcing account creation. Provide tracking, cancellation, returns, refunds, complaints and support routes where available, including alternatives to inaccessible documents or labels. |
| Feedback and focus | Make status, instructions, changes and escalation understandable and available across supported modes. Distinguish the order state from payment and email delivery; do not promise a receipt was sent or an order confirmed without evidence. |
| Recovery and evidence | Test returning later without an account, failed lookup, support, return instructions and refund status. Ensure lookup does not expose another person's order. |
| References | [Order confirmation](Section%2020%3A%20Order%20Confirmation%20Standards.md), [customer communications](Section%2032%3A%20Customer%20Communications%20and%20Complaints%20Standards.md); **FT-17, FT-18**; [QA communications](Fair_Trade_Outcome_Led_QA_Matrix.md#section-32-customer-communications-and-complaints-standards). |

## Maintain and verify

Keep the flows aligned with the numbered guidance and matrix at the same revision. When changing an action, state, focus rule or recovery branch, review its diagram, text, FT mapping, FTQA scenario and linked standards together. Check links and Mermaid syntax. Record assumptions and platform-specific implementation differences; do not turn untested illustrative behaviour into a claim of accessibility or conformance.
