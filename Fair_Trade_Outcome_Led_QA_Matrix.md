# Fair Trade outcome-led QA matrix

Use the [platform-specific pattern and component tests](Platform_Testing.md) to select and record web, iOS and Android checks for each applicable FTQA scenario.

Use this matrix to plan and record how a retail service performs against the outcomes in all 37 Fair Trade sections. Each row identifies an intended outcome and how to observe it on the actual service or in its assurance records. Record execution and research results for the assessed build and scope.

Fair Trade source baseline `01f776113d15e33cc8c92acdb40348dd1b8bc4ad` records the revision used to develop this matrix, not an assertion that later guidance is unchanged. When a section, example, flow, requirement or related source changes, review the affected scenario, outcome, FT/FTQA mapping and evidence against the selected revision. Record the comparison, decisions and unresolved differences; do not silently change the baseline or claim a row is current without review. Use this matrix with [POUR+S interaction acceptance](POURS-interaction-acceptance.md) and the [worked guest journey](worked-guest-shopping-journey.md).

## Start a service assessment

1. Record the customer goal, journey, variants and states, release or fixture, test accounts and integrations, support commitments, customer groups, jurisdictions and decision owner. Leave unknowns open. Decide applicability before running a check.
2. Use a representative build and synthetic customer, order and payment-provider test data. Select supported operating system, browser, device, input and assistive technology combinations with versions. Include keyboard, touch, desktop and mobile screen readers, zoom or magnification, forced colours, speech input and other relevant methods within the service’s support scope. Record coverage gaps.
3. For each row, use its section’s scenario, then perform the check. Compare the observation with the stated outcome. Exercise success, failure, pending, unavailable, cancellation and recovery states where relevant. For supplier handoffs, test the integrated journey and record each party’s scope.
4. Use automation for detectable conditions on each rendered page and state, including applicable axe-core rules in the [axe rule descriptions](https://github.com/Double-FW/QA_Accessibility_Testing/blob/4c4022c9498927ccd922de2d0c675f1d766568a5/AXE_Test_AA_Rule_Descriptions.md). Record the tool, version, rule and scope. A clean scan is evidence for the rules that ran.
5. Run the relevant keyboard and non-assistive-technology manual checks. Independently exercise supported desktop and mobile assistive technology combinations, recording names, roles, states, focus, reading order and actual feedback. Use the [canonical library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/4c4022c9498927ccd922de2d0c675f1d766568a5/Canonical%20Test%20Library.md), [test approach](https://github.com/Double-FW/QA_Accessibility_Testing/blob/4c4022c9498927ccd922de2d0c675f1d766568a5/Testing_Approach.md) and [automated-to-manual cross-reference](https://github.com/Double-FW/QA_Accessibility_Testing/blob/4c4022c9498927ccd922de2d0c675f1d766568a5/Automated-to-Manual%20Cross-Reference%20for%20the%20Canonical%20Accessibility%20Tests.md).
6. Include disabled and neurodivergent people who use relevant access methods in research. For each applicable outcome row, give participants a realistic goal, observe whether and how they reach the expected result, and ask what was understandable, difficult or satisfactory. Distinguish independent completion, participant-chosen assistance and assistance forced by a barrier. Include people unable to start or finish. An authorised research owner adapts tasks, consent and access arrangements.
7. Record actual observations and decisions using the evidence fields below. A row can include several checks and configurations. Record each result separately and keep untested work visible.

## Interpretation and traceability

The CTL numbers under each section are **candidate canonical requirements** relevant to that section’s scenario. Their exact titles appear in the [canonical test index](#canonical-test-index). Read the original requirement and supported user behaviour before using it. A CTL reference covers its stated condition. The retail scenarios, outcomes and research checks are local additions identified by FTQA row IDs.

For WCAG 2.2 A/AA claims, consult the [canonical relationship register](https://github.com/Double-FW/QA_Accessibility_Testing/blob/4c4022c9498927ccd922de2d0c675f1d766568a5/Canonical_WCAG_AA_Relationship_Register.md) and evaluate the full applicable success criterion, conditions and exceptions. A CTL pass, axe pass, individual manual result or satisfaction result does not establish whole-page or whole-service conformance. Keep WCAG findings, Fair Trade requirements, recommended practice, user research and release decisions separately attributable. Apply the [assurance framework](https://github.com/Double-FW/QA_Accessibility_Testing/blob/4c4022c9498927ccd922de2d0c675f1d766568a5/Accessibility_Assurance_Framework_and_Execution_Model.md) and the service’s agreed standards baseline.

A pass requires the expected outcome to be observed in the declared environment. Use `pass`, `fail`, `blocked`, `cannot_tell`, `not_tested`, `not_applicable` or `tool_error` for each check and configuration. Give a reason for a blocked or inapplicable result. Record the release decision, risk acceptance and conditions separately. Do not infer confidence or satisfaction from a technical pass.

## Ethics and participation

Invite affected people through an approved, accessible and voluntary research process. Give participants influence over questions and interpretation, offer their chosen access arrangements and breaks, and compensate appropriately. Record coverage and missing perspectives. [Nothing About Us Without Us](https://github.com/Double-FW/Data_Ethics_and_Disability/blob/dabdb081d8fcc80a1939b1c6f3f74e145e09bf75/Nothing_About_Us_Without_Us.md)

Collect the minimum evidence needed for the stated decision. Separate contact and accommodation details from findings where practical. Explain recording and obtain appropriate permission, restrict access, define retention and deletion, and assess re-identification risks before publishing aggregates or quotations. A pseudonym does not by itself make a record anonymous. Avoid inferring disability, diagnosis or health from device settings, assistive-technology use, voice or behaviour. An accessible route must remain available without optional analytics or AI-training reuse. [Ethical use of data](https://github.com/Double-FW/Data_Ethics_and_Disability/blob/dabdb081d8fcc80a1939b1c6f3f74e145e09bf75/Ethical%20and%20Inclusive%20Use%20of%20Data%20Relating%20to%20Disabled%20People.md) · [Assistive technology data flows](https://github.com/Double-FW/Data_Ethics_and_Disability/blob/dabdb081d8fcc80a1939b1c6f3f74e145e09bf75/Assistive_Technology_Data_Flows_Risks_and_Review.md)

Plan qualitative breadth and quantitative sample needs for the actual audience and decision. Do not invent prevalence, representative percentages, pass thresholds or a universal acceptable task time. For satisfaction, ask customers what met or fell short of their needs and expectations. Consider completion, understanding, choice, effort, continuity, confidence, dignity and support. Report waiting, retries and chosen assistance in context. [Rolling research and comparison guidance](https://github.com/Double-FW/QA_Accessibility_Testing/blob/4c4022c9498927ccd922de2d0c675f1d766568a5/Persona_Led_Reporting/Rolling_Research_and_AB_Testing.md)

## Evidence record

Record one result per row, scenario, build and configuration. Link restricted evidence instead of copying participant data into a shared report.

| Field | Record |
|---|---|
| Source and scope | FTQA ID, Fair Trade section and commit, outcome, relevant CTL IDs and source revision, local baseline and applicability |
| Setup | Service and build, route, journey and variant, starting state, test data, supplier and device/OS/browser/input/AT versions |
| Method | Automated rule and version, manual or assistive-technology procedure, or research task and approved evidence method |
| Result | Expected outcome, actual observation, status, impact and evidence or defect reference |
| Follow-up | Responsible owner, next action, retest build and result, decision or exception reference where applicable |

## Section-by-section outcome matrix

Each row’s expected outcome is the condition in its first column. Run its section’s scenario and check, then assess the same outcome through the appropriate participant task. Record unsupported states and missing evidence.

### Section 1: Introduction

[Source guidance](Section%201%3A%20Introduction.md) · **Scenario** Enter from a search result; open a product, change state and use Back.

**Candidate canonical checks** CTL-044, CTL-045, CTL-052, CTL-053, CTL-054, CTL-151, CTL-158. See the [canonical test index](#canonical-test-index) for names and source.

| ID | Desired outcome | Test or research approach |
|---|---|---|
| FTQA-01-01 | Current location and page purpose | Identify the page title, main heading and landmark at each transition. |
| FTQA-01-02 | Available action | Navigate the controls and verify each action communicates its purpose. |
| FTQA-01-03 | Changes and next step | Trigger an add and an error; compare the visible result with the programmatic status and next action. |
| FTQA-01-04 | Independent understanding | Ask the participant to explain where they are, what changed and how they would continue. |

### Section 2: Implementation Principles

[Source guidance](Section%202%3A%20Implementation%20Principles.md) · **Scenario** Exercise one native form, disclosure and dynamic update in the host.

**Candidate canonical checks** CTL-060, CTL-071, CTL-073, CTL-091, CTL-092, CTL-151, CTL-157. See the [canonical test index](#canonical-test-index) for names and source.

| ID | Desired outcome | Test or research approach |
|---|---|---|
| FTQA-02-01 | Control identity and purpose | Inspect name and role, and exercise each control by keyboard, touch and supported speech input. |
| FTQA-02-02 | Current state | Compare selected, expanded and unavailable visual states with exposed state. |
| FTQA-02-03 | Meaningful change | Trigger the update and check that the same result is available visually and to assistive technology. |
| FTQA-02-04 | Next action and recovery | Continue from the changed state and recover without losing context. |

### Section 3: Semantic Page Architecture

[Source guidance](Section%203%3A%20Semantic%20Page%20Architecture.md) · **Scenario** Inspect a home page, results page and checkout step at desktop and mobile widths.

**Candidate canonical checks** CTL-044, CTL-045, CTL-048, CTL-049, CTL-050, CTL-052, CTL-053, CTL-054, CTL-056, CTL-060. See the [canonical test index](#canonical-test-index) for names and source.

| ID | Desired outcome | Test or research approach |
|---|---|---|
| FTQA-03-01 | Page identity | Verify document title and primary heading identify the actual page. |
| FTQA-03-02 | Sections and information | Navigate landmarks and headings and check their labels, sequence and content relationships. |
| FTQA-03-03 | Next action and bypass | Use the skip link and navigate from main content to the next task action. |
| FTQA-03-04 | Non-visual orientation | Have a participant locate a named section and explain where they are without a visual prompt. |

### Section 4: Form Architecture Standards

[Source guidance](Section%204%3A%20Form%20Architecture%20Standards.md) · **Scenario** Complete guest contact, delivery and payment-method forms with synthetic data.

**Candidate canonical checks** CTL-072, CTL-073, CTL-078, CTL-080, CTL-111, CTL-113, CTL-116, CTL-118, CTL-119, CTL-129, CTL-133. See the [canonical test index](#canonical-test-index) for names and source.

| ID | Desired outcome | Test or research approach |
|---|---|---|
| FTQA-04-01 | Task purpose | Identify the form purpose and step before entering any data. |
| FTQA-04-02 | Required information and reason | Compare visible labels, required indicators and instructions with programmatic associations and participant understanding. |
| FTQA-04-03 | Validation and recovery | Submit missing or malformed values, locate each error, correct it and confirm valid entries remain. |
| FTQA-04-04 | Continue successfully | Submit by Enter and button and verify accepted values reach the intended next step. |

### Section 5: Validation Standards

[Source guidance](Section%205%3A%20Validation%20Standards.md) · **Scenario** Submit invalid email and postcode together, then correct them one at a time.

**Candidate canonical checks** CTL-002, CTL-079, CTL-122, CTL-123, CTL-124, CTL-125, CTL-126, CTL-127, CTL-128, CTL-129, CTL-130. See the [canonical test index](#canonical-test-index) for names and source.

| ID | Desired outcome | Test or research approach |
|---|---|---|
| FTQA-05-01 | What and where failed | Check the summary and inline errors identify the affected fields in text and through assistive technology. |
| FTQA-05-02 | Why and how to fix | Read the actual message and attempt the stated correction without external help. |
| FTQA-05-03 | Resolution | Correct each field and verify its error and invalid state clear only when valid. |
| FTQA-05-04 | Recovery and preservation | Follow summary links, retain valid data and successfully resubmit. |

### Section 6: Authentication Standards

[Source guidance](Section%206%3A%20Authentication%20Standards.md) · **Scenario** Sign in, use show password, reset credentials and exercise a test provider challenge.

**Candidate canonical checks** CTL-071, CTL-072, CTL-073, CTL-078, CTL-091, CTL-092, CTL-118, CTL-122, CTL-126, CTL-129, CTL-134. See the [canonical test index](#canonical-test-index) for names and source.

| ID | Desired outcome | Test or research approach |
|---|---|---|
| FTQA-06-01 | Reason and required information | Check the sign-in purpose, field labels, instructions and supported alternatives are discoverable. |
| FTQA-06-02 | Success and failure | Run valid and invalid synthetic sign-ins and verify feedback corresponds to the actual session state. |
| FTQA-06-03 | Recovery and alternatives | Use password reset, paste, a password manager and any supported alternative; check expiry, resend and cancellation. |
| FTQA-06-04 | Return to task | Complete or cancel provider verification and check the customer returns to the original journey with safe state preserved. |

### Section 7: Focus Management Standards

[Source guidance](Section%207%3A%20Focus%20Management%20Standards.md) · **Scenario** Tab through checkout, open and close a filter dialog, submit errors and remove a basket item.

**Candidate canonical checks** CTL-061, CTL-091, CTL-094, CTL-095, CTL-097, CTL-099, CTL-100, CTL-101, CTL-102, CTL-148. See the [canonical test index](#canonical-test-index) for names and source.

| ID | Desired outcome | Test or research approach |
|---|---|---|
| FTQA-07-01 | Current focus | Observe a visible, unobscured indicator and its exposed target through each transition. |
| FTQA-07-02 | Reason for movement | Open, close and submit the relevant state and check movement follows the action and intended context. |
| FTQA-07-03 | Available actions | Verify the focused target has a usable name and the next controls are reachable. |
| FTQA-07-04 | Continuation | Close the dialog or remove the active item and continue from the restored or logical fallback position. |

### Section 8: Announcement and Live Region Standards

[Source guidance](Section%208%3A%20Announcement%20and%20Live%20Region%20Standards.md) · **Scenario** Add to basket, apply a filter, trigger a failed update and wait for confirmation.

**Candidate canonical checks** CTL-150, CTL-151, CTL-152, CTL-153, CTL-155, CTL-156, CTL-157, CTL-158, CTL-159, CTL-160. See the [canonical test index](#canonical-test-index) for names and source.

| ID | Desired outcome | Test or research approach |
|---|---|---|
| FTQA-08-01 | What changed | Compare the visible result, data state and programmatic status for the same event. |
| FTQA-08-02 | Success or failure | Simulate both outcomes and verify the feedback matches the service response. |
| FTQA-08-03 | Recovery and next action | Find the persistent result and activate the appropriate next step or retry. |
| FTQA-08-04 | Interruption and focus | Check non-critical updates do not steal focus or produce competing repetitive messages. |

### Section 9: Search Standards

[Source guidance](Section%209%3A%20Search%20Standards.md) · **Scenario** Search for a known item and a nonsense query, then refine and return from a result.

**Candidate canonical checks** CTL-071, CTL-072, CTL-073, CTL-091, CTL-112, CTL-136, CTL-145, CTL-146, CTL-149, CTL-150, CTL-151. See the [canonical test index](#canonical-test-index) for names and source.

| ID | Desired outcome | Test or research approach |
|---|---|---|
| FTQA-09-01 | Search location and scope | Find the labelled search region and verify the purpose and submitted query. |
| FTQA-09-02 | Completion and count | Submit by Enter and button; check the count and items match the final query. |
| FTQA-09-03 | Refinement | Select or bypass suggestions, change the query and verify the correct current results. |
| FTQA-09-04 | No-results recovery | Submit the nonsense query and use the offered browse or refinement route. |

### Section 10: Filter Standards

[Source guidance](Section%2010%3A%20Filter%20Standards.md) · **Scenario** Apply two filters, remove one, clear all, and test a failed update.

**Candidate canonical checks** CTL-004, CTL-071, CTL-080, CTL-091, CTL-120, CTL-121, CTL-149, CTL-151, CTL-157, CTL-172, CTL-173, CTL-174. See the [canonical test index](#canonical-test-index) for names and source.

| ID | Desired outcome | Test or research approach |
|---|---|---|
| FTQA-10-01 | Available filter choices | Find groups and identify the option, state and meaning using the supported inputs. |
| FTQA-10-02 | Active selection | Apply a choice and compare the selected control, summary and resulting products. |
| FTQA-10-03 | Remove and reset | Remove one filter and clear all; verify selection, count and URL or history state remain consistent. |
| FTQA-10-04 | Changed results and context | Trigger a delayed or failed update and confirm only the applied state is reported and focus remains usable. |

### Section 11: Sort Standards

[Source guidance](Section%2011%3A%20Sort%20Standards.md) · **Scenario** Choose price ascending, then rating, with an intentionally delayed response.

**Candidate canonical checks** CTL-004, CTL-071, CTL-072, CTL-091, CTL-149, CTL-151, CTL-157. See the [canonical test index](#canonical-test-index) for names and source.

| ID | Desired outcome | Test or research approach |
|---|---|---|
| FTQA-11-01 | Current and available orders | Identify the labelled control and selected value, including its programmatic state. |
| FTQA-11-02 | Correct reordering | Compare the first and last visible product values with the selected order. |
| FTQA-11-03 | Change feedback | Verify the final status describes the applied order and a stale response cannot replace it. |
| FTQA-11-04 | Restore or revise | Use Back or revise the selection and check the resulting order and focus remain understandable. |

### Section 12: Pagination Standards

[Source guidance](Section%2012%3A%20Pagination%20Standards.md) · **Scenario** Navigate numbered pages and a Load more variant, then use Back and reach the final results.

**Candidate canonical checks** CTL-071, CTL-091, CTL-092, CTL-136, CTL-144, CTL-149, CTL-150, CTL-151. See the [canonical test index](#canonical-test-index) for names and source.

| ID | Desired outcome | Test or research approach |
|---|---|---|
| FTQA-12-01 | Current position | Compare current-page marker and displayed range with actual results. |
| FTQA-12-02 | Previous and remaining content | Navigate forward and backward or append results; verify the range, order and available previous items. |
| FTQA-12-03 | Navigation options | Use keyboard, touch and supported assistive technology to reach and activate page or load controls. |
| FTQA-12-04 | End and recovery | Reach the final page or trigger a failed load; verify a clear end or retry and logical focus. |

### Section 13: Product Listing Standards

[Source guidance](Section%2013%3A%20Product%20Listing%20Standards.md) · **Scenario** Compare two product cards, including similarly named variants and a sponsored result.

**Candidate canonical checks** CTL-001, CTL-034, CTL-035, CTL-039, CTL-060, CTL-071, CTL-073, CTL-081, CTL-091, CTL-136, CTL-188, CTL-195. See the [canonical test index](#canonical-test-index) for names and source.

| ID | Desired outcome | Test or research approach |
|---|---|---|
| FTQA-13-01 | Identity and relevance | Inspect the product name, meaningful image alternative, promotion and sponsored label. |
| FTQA-13-02 | Price and availability | Compare the displayed and announced price and stock with the underlying product data. |
| FTQA-13-03 | Distinct actions | Use a screen-reader controls list and speech input to identify and activate the intended card action. |
| FTQA-13-04 | Comparison | Ask the participant to compare two products and explain which they would choose and why. |

### Section 14: Product Detail Standards

[Source guidance](Section%2014%3A%20Product%20Detail%20Standards.md) · **Scenario** Open a product with two sizes, select an option and add it to the basket.

**Candidate canonical checks** CTL-034, CTL-039, CTL-071, CTL-072, CTL-080, CTL-091, CTL-120, CTL-151, CTL-157, CTL-195. See the [canonical test index](#canonical-test-index) for names and source.

| ID | Desired outcome | Test or research approach |
|---|---|---|
| FTQA-14-01 | Product and important details | Read product identity, features and meaningful alternatives without relying on the image. |
| FTQA-14-02 | Price and availability | Change a variant and compare its displayed and programmatic stock and price. |
| FTQA-14-03 | Available options | Operate the variant and quantity controls and verify the selected state. |
| FTQA-14-04 | Purchase consequence | Add the chosen variant and verify the actual basket item, quantity and price. |

### Section 15: Basket Standards

[Source guidance](Section%2015%3A%20Basket%20Standards.md) · **Scenario** Add two variants, change quantity, remove one and restore it where supported.

**Candidate canonical checks** CTL-071, CTL-073, CTL-091, CTL-092, CTL-097, CTL-101, CTL-129, CTL-151, CTL-157, CTL-158. See the [canonical test index](#canonical-test-index) for names and source.

| ID | Desired outcome | Test or research approach |
|---|---|---|
| FTQA-15-01 | Basket contents and quantities | Identify each line item and its variant; change quantity and compare visible and stored values. |
| FTQA-15-02 | Basket value | Recalculate subtotal and compare it with displayed and announced values. |
| FTQA-15-03 | Delivery implications | Find eligibility or known charges and verify unknown charges are identified as pending. |
| FTQA-15-04 | Next actions and recovery | Remove an item, check focus and feedback, then restore or continue without changing another line. |

### Section 16: Delivery Selection Standards

[Source guidance](Section%2016%3A%20Delivery%20Selection%20Standards.md) · **Scenario** Compare shipping and collection, select a slot, then make that slot unavailable.

**Candidate canonical checks** CTL-004, CTL-071, CTL-072, CTL-080, CTL-091, CTL-120, CTL-151, CTL-157. See the [canonical test index](#canonical-test-index) for names and source.

| ID | Desired outcome | Test or research approach |
|---|---|---|
| FTQA-16-01 | Available methods and restrictions | Read method names, availability and restriction information in the supported input modes. |
| FTQA-16-02 | Cost and timing | Compare each option’s charge and promised time with the actual selection. |
| FTQA-16-03 | Selected option | Select each radio choice and inspect its unique submitted value and displayed state. |
| FTQA-16-04 | Expired option recovery | Expire the selected slot, select another and verify the revised charge and total before payment. |

### Section 17: Order Summary Standards

[Source guidance](Section%2017%3A%20Order%20Summary%20Standards.md) · **Scenario** Review a test order containing discounts, a delivery selection and a payment method.

**Candidate canonical checks** CTL-071, CTL-081, CTL-091, CTL-129, CTL-151, CTL-157. See the [canonical test index](#canonical-test-index) for names and source.

| ID | Desired outcome | Test or research approach |
|---|---|---|
| FTQA-17-01 | Items and cost | Compare line items, quantities, promotions, delivery charge and final amount with the backing order. |
| FTQA-17-02 | Delivery and payment choice | Confirm the selected method and delivery arrangement are identifiable without exposing sensitive credentials. |
| FTQA-17-03 | Edit and return | Change delivery or basket and return to review; verify changed totals and retained valid details. |
| FTQA-17-04 | Commitment and next step | Read and activate the final action only after confirming its consequence and amount. |

### Section 18: Checkout Flow Standards

[Source guidance](Section%2018%3A%20Checkout%20Flow%20Standards.md) · **Scenario** Complete guest and signed-in checkout variants, including an interrupted session.

**Candidate canonical checks** CTL-044, CTL-045, CTL-054, CTL-061, CTL-071, CTL-091, CTL-097, CTL-129, CTL-144, CTL-148. See the [canonical test index](#canonical-test-index) for names and source.

| ID | Desired outcome | Test or research approach |
|---|---|---|
| FTQA-18-01 | Current progress and task | Identify the page, current step, completed steps and the information requested. |
| FTQA-18-02 | Available actions | Use Back, edit and continue with keyboard and the supported assistive technology. |
| FTQA-18-03 | Remaining effort | Check the progress indicator and instructions communicate relevant steps without implying a completed payment. |
| FTQA-18-04 | Purchase commitment | Verify payment-method selection is distinct from the final order action and that the confirmed order reflects the reviewed values. |

### Section 19: Payment Standards

[Source guidance](Section%2019%3A%20Payment%20Standards.md) · **Scenario** Use payment-provider test mode for success, decline, challenge and lost response.

**Candidate canonical checks** CTL-071, CTL-072, CTL-080, CTL-091, CTL-120, CTL-129, CTL-150, CTL-151, CTL-158. See the [canonical test index](#canonical-test-index) for names and source.

| ID | Desired outcome | Test or research approach |
|---|---|---|
| FTQA-19-01 | Amount and method | Compare the selected method and final charge with the review and provider state. |
| FTQA-19-02 | Processing and outcome | Observe visible and programmatic processing, then compare success or decline with provider and order records. |
| FTQA-19-03 | Unknown result recovery | Drop the response and check status without starting another payment; verify no duplicate order or charge. |
| FTQA-19-04 | Safe alternative | For a confirmed decline, choose an offered alternative or retry only when safe and retain valid order details. |

### Section 20: Order Confirmation Standards

[Source guidance](Section%2020%3A%20Order%20Confirmation%20Standards.md) · **Scenario** Complete a test order, close confirmation and recover it as a guest.

**Candidate canonical checks** CTL-044, CTL-045, CTL-054, CTL-071, CTL-091, CTL-136, CTL-148, CTL-151. See the [canonical test index](#canonical-test-index) for names and source.

| ID | Desired outcome | Test or research approach |
|---|---|---|
| FTQA-20-01 | Order and payment outcome | Compare the confirmation with actual order and payment records, including pending order creation. |
| FTQA-20-02 | Reference and delivery | Locate the order reference and the selected delivery or collection details. |
| FTQA-20-03 | Next actions | Use receipt, tracking and support links and check email status is described only when known. |
| FTQA-20-04 | Guest recovery | Return without an account, verify access and retrieve the same order or use the accessible support route. |

### Section 21: Loading State Standards

[Source guidance](Section%2021%3A%20Loading%20State%20Standards.md) · **Scenario** Delay a search and a test payment, then allow success and simulate a failure.

**Candidate canonical checks** CTL-071, CTL-091, CTL-135, CTL-150, CTL-151, CTL-153, CTL-158, CTL-159, CTL-160. See the [canonical test index](#canonical-test-index) for names and source.

| ID | Desired outcome | Test or research approach |
|---|---|---|
| FTQA-21-01 | Start of processing | Activate the action and observe a meaningful visual and programmatic processing state. |
| FTQA-21-02 | Waiting and continuation | Determine whether the customer may continue, and verify useful controls and support remain reachable. |
| FTQA-21-03 | Action required | Simulate a long wait or provider challenge and confirm the next safe action is explained. |
| FTQA-21-04 | Completion or failure | Resolve the request and compare the final result with the actual service state without duplicate announcements. |

### Section 22: Error Handling Standards

[Source guidance](Section%2022%3A%20Error%20Handling%20Standards.md) · **Scenario** Trigger invalid input, expired delivery, a confirmed decline and an unknown payment outcome.

**Candidate canonical checks** CTL-002, CTL-079, CTL-122, CTL-123, CTL-124, CTL-125, CTL-126, CTL-128, CTL-129, CTL-151. See the [canonical test index](#canonical-test-index) for names and source.

| ID | Desired outcome | Test or research approach |
|---|---|---|
| FTQA-22-01 | What and why failed | Check each visible and programmatic error identifies the known problem without inventing a cause. |
| FTQA-22-02 | How to fix | Follow the instructions to a relevant control or support route and preserve safe previous input. |
| FTQA-22-03 | Retry appropriateness | Offer retry for confirmed safe cases and status checking for an unresolved payment. |
| FTQA-22-04 | Alternatives | Find another delivery or payment method, or accessible support, and complete or record the blocked outcome. |

### Section 23: Retry Standards

[Source guidance](Section%2023%3A%20Retry%20Standards.md) · **Scenario** Simulate a failed search, expired slot, confirmed decline and pending payment.

**Candidate canonical checks** CTL-071, CTL-081, CTL-091, CTL-112, CTL-129, CTL-151, CTL-158. See the [canonical test index](#canonical-test-index) for names and source.

| ID | Desired outcome | Test or research approach |
|---|---|---|
| FTQA-23-01 | Failure explanation | Identify the failed operation and its effect on the current task. |
| FTQA-23-02 | Retry decision | Show retry only where the previous operation is confirmed safe and applicable. |
| FTQA-23-03 | Retry consequence | Activate once and verify the announced operation and actual state match. |
| FTQA-23-04 | Preservation and alternative | Check valid details remain and find another route or support when retry is unavailable. |

### Section 24: Session Management Standards

[Source guidance](Section%2024%3A%20Session%20Management%20Standards.md) · **Scenario** Trigger an expiry warning, extend where available, then expire and resume guest and signed-in sessions.

**Candidate canonical checks** CTL-071, CTL-091, CTL-129, CTL-150, CTL-151, CTL-197, CTL-198, CTL-199. See the [canonical test index](#canonical-test-index) for names and source.

| ID | Desired outcome | Test or research approach |
|---|---|---|
| FTQA-24-01 | Current status and remaining time | Compare accessible warning and displayed expiry with the test session deadline. |
| FTQA-24-02 | Extension | Exercise the offered action by keyboard and supported AT; confirm the server has extended the session. |
| FTQA-24-03 | Recovery options | Expire the session and use re-authentication or guest recovery to return to the task. |
| FTQA-24-04 | Preservation | Compare restored details, revalidated price and slot, and any existing pending payment attempt. |

### Section 25: WCAG 2.2 Mapping

[Source guidance](Section%2025%3A%20WCAG%202.2%20Mapping.md) · **Scenario** Select representative full pages and complete checkout processes against the adopted baseline.

**Candidate canonical checks** CTL-001, CTL-008, CTL-014, CTL-016, CTL-018, CTL-044, CTL-048, CTL-071, CTL-091, CTL-151. See the [canonical test index](#canonical-test-index) for names and source.

| ID | Desired outcome | Test or research approach |
|---|---|---|
| FTQA-25-01 | Applicable scope and baseline | Record WCAG version, level, pages, complete processes and supported configurations. |
| FTQA-25-02 | Access and understanding | Run mapped technical checks and research tasks for finding, understanding and operating the journey. |
| FTQA-25-03 | Control and confidence | Observe error correction, choice and recovery; ask participants about confidence without inferring it from completion. |
| FTQA-25-04 | Traceability | Use the canonical relationship register for criterion claims and record incomplete coverage separately. |

### Section 26: Screen Reader Test Scripts

[Source guidance](Section%2026%3A%20Screen%20Reader%20Test%20Scripts.md) · **Scenario** Execute the section’s journey scripts on a representative build and agreed screen-reader/browser combinations.

**Candidate canonical checks** CTL-044, CTL-048, CTL-071, CTL-091, CTL-092, CTL-095, CTL-101, CTL-123, CTL-129, CTL-145, CTL-151. See the [canonical test index](#canonical-test-index) for names and source.

| ID | Desired outcome | Test or research approach |
|---|---|---|
| FTQA-26-01 | Discover and evaluate | Run search, comparison and selection scripts and record participant or tester observations. |
| FTQA-26-02 | Purchase and recover | Run basket, checkout, payment, confirmation and safe failure scripts in test mode. |
| FTQA-26-03 | Configuration coverage | Record OS, browser, AT and versions, input mode, task and variant; identify unsupported or untested combinations. |
| FTQA-26-04 | Usable evidence | Record expected and observed result, scope, evidence reference and retest status for each script. |

### Section 27: Accessibility Acceptance Criteria

[Source guidance](Section%2027%3A%20Accessibility%20Acceptance%20Criteria.md) · **Scenario** Review the candidate build and its scoped technical, manual, assistive technology and research evidence.

**Candidate canonical checks** CTL-091, CTL-092, CTL-094, CTL-095, CTL-122, CTL-129, CTL-151, CTL-197. See the [canonical test index](#canonical-test-index) for names and source.

| ID | Desired outcome | Test or research approach |
|---|---|---|
| FTQA-27-01 | Understand and navigate | Assess whether critical journey evidence shows location, content and next steps are available. |
| FTQA-27-02 | Interact and complete | Check keyboard, touch and supported AT results against each applicable acceptance condition. |
| FTQA-27-03 | Recover | Inspect the actual error, timeout and pending-payment recovery evidence, including unresolved states. |
| FTQA-27-04 | Release decision | Record blockers, evidence gaps, decision owner and any permitted non-blocking exception separately from test results. |

### Section 28: Research and Optimisation Requirements

[Source guidance](Section%2028%3A%20Research%20and%20Optimisation%20Requirements.md) · **Scenario** Plan a research cycle across discovery, checkout and recovery with affected customers.

**Candidate canonical checks** CTL-107, CTL-129, CTL-151, CTL-158. See the [canonical test index](#canonical-test-index) for names and source.

| ID | Desired outcome | Test or research approach |
|---|---|---|
| FTQA-28-01 | Independent completion | Observe the intended task and distinguish chosen assistance from forced assistance. |
| FTQA-28-02 | Recovery | Simulate a realistic interruption and observe whether participants can continue and understand the outcome. |
| FTQA-28-03 | Trust and efficiency | Ask about confidence and perceived effort, while recording retries and waiting without imposing a universal time threshold. |
| FTQA-28-04 | Research influence | Document who participated, access accommodations, gaps, findings, owner decisions and what changed. |

### Section 29: Dark Patterns and Inclusive Experience Review

[Source guidance](Section%2029%3A%20Dark%20Patterns%20and%20Inclusive%20Experience%20Review.md) · **Scenario** Review offers, consent, subscriptions, costs and cancellation using equivalent customer tasks.

**Candidate canonical checks** CTL-071, CTL-073, CTL-081, CTL-091, CTL-112, CTL-136, CTL-157. See the [canonical test index](#canonical-test-index) for names and source.

| ID | Desired outcome | Test or research approach |
|---|---|---|
| FTQA-29-01 | Available choices | Find and operate both acceptance and refusal routes with all supported inputs. |
| FTQA-29-02 | Meaning and cost | Compare the choices, full recurring costs and consequences before commitment. |
| FTQA-29-03 | Change decisions | Decline, withdraw consent or find cancellation and confirm the recorded state. |
| FTQA-29-04 | Freedom from pressure | Observe and ask whether wording, urgency or unequal steps made the choice harder; record design evidence and participant accounts. |

### Section 30: EN 301 549 Mapping

[Source guidance](Section%2030%3A%20EN%20301%20549%20Mapping.md) · **Scenario** Map each in-scope web, software, document and support surface to the selected EN edition.

**Candidate canonical checks** CTL-001, CTL-008, CTL-014, CTL-016, CTL-044, CTL-048, CTL-071, CTL-091, CTL-151. See the [canonical test index](#canonical-test-index) for names and source.

| ID | Desired outcome | Test or research approach |
|---|---|---|
| FTQA-30-01 | Applicable edition and clauses | Record jurisdiction, standard edition, surface, clause and owner confirmation. |
| FTQA-30-02 | Equivalent access and understanding | Run relevant web, device, document and communication checks for the affected surface. |
| FTQA-30-03 | Control and completion | Exercise the integrated journey across supplier boundaries and record the observed scope. |
| FTQA-30-04 | Traceability and evidence | Link each mapped obligation to its test, result and evidence, and flag unmapped or untested requirements. |

### Section 31: European Accessibility Act Annex I Mapping

[Source guidance](Section%2031%3A%20European%20Accessibility%20Act%20Annex%20I%20Mapping.md) · **Scenario** Scope the EAA service and applicable national implementation, including product information and payment.

**Candidate canonical checks** CTL-071, CTL-072, CTL-091, CTL-120, CTL-129, CTL-151. See the [canonical test index](#canonical-test-index) for names and source.

| ID | Desired outcome | Test or research approach |
|---|---|---|
| FTQA-31-01 | Legal applicability | Record the service, jurisdiction, applicable provision, assessment date and decision owner. |
| FTQA-31-02 | Product accessibility information | Where supplied and applicable, find and read the product’s relevant accessibility information before purchase. |
| FTQA-31-03 | Identification and payment | Test supported verification and payment paths, including provider return and recovery. |
| FTQA-31-04 | Outcome evidence | Trace applicable provisions to scoped tests, observed results and unresolved requirements without inferring legal compliance. |

### Section 32: Customer Communications and Complaints Standards

[Source guidance](Section%2032%3A%20Customer%20Communications%20and%20Complaints%20Standards.md) · **Scenario** As a guest, find support, submit a complaint and seek return or refund information.

**Candidate canonical checks** CTL-071, CTL-072, CTL-079, CTL-091, CTL-122, CTL-126, CTL-136, CTL-151. See the [canonical test index](#canonical-test-index) for names and source.

| ID | Desired outcome | Test or research approach |
|---|---|---|
| FTQA-32-01 | Assistance channels | Find accessible support options, opening hours and equivalent alternatives. |
| FTQA-32-02 | Complaint submission | Complete and submit a synthetic complaint with labels, validation and preserved input. |
| FTQA-32-03 | Next steps and timing | Find the acknowledgement, reference, status and stated response expectations. |
| FTQA-32-04 | Escalation and after-sales | Locate escalation, return instructions, an accessible label alternative and refund status without an account. |

### Section 33: Accessibility Statements and Conformance Claims

[Source guidance](Section%2033%3A%20Accessibility%20Statements%20and%20Conformance%20Claims.md) · **Scenario** Locate and review the current statement from a representative service journey.

**Candidate canonical checks** CTL-044, CTL-048, CTL-054, CTL-071, CTL-091, CTL-136. See the [canonical test index](#canonical-test-index) for names and source.

| ID | Desired outcome | Test or research approach |
|---|---|---|
| FTQA-33-01 | Service access and support | Find the statement and usable contact routes via keyboard, screen reader and mobile. |
| FTQA-33-02 | Known issues | Locate scope, limitations, affected functions and any stated alternatives. |
| FTQA-33-03 | Report a barrier | Follow the complaint route and identify the expected response or escalation. |
| FTQA-33-04 | Claim accuracy | Compare every standard, edition, scope and conformance claim with approved evidence and review date. |

### Section 34: Evidence, Audit and Assurance Framework

[Source guidance](Section%2034%3A%20Evidence%2C%20Audit%20and%20Assurance%20Framework.md) · **Scenario** Trace a synthetic checkout defect through the evidence and assurance records.

**Candidate canonical checks** CTL-071, CTL-091, CTL-122, CTL-129, CTL-151. See the [canonical test index](#canonical-test-index) for names and source.

| ID | Desired outcome | Test or research approach |
|---|---|---|
| FTQA-34-01 | Evidence exists | Locate the source requirement, tested build, scenario, configuration and observed result. |
| FTQA-34-02 | Finding and remediation | Follow the defect to owner, status, customer impact and retest evidence. |
| FTQA-34-03 | Evidence scope | Separate automated, manual, AT, participant and supplier evidence and identify gaps. |
| FTQA-34-04 | Sustained assurance | Compare the release decision with remaining blockers and recheck evidence after a relevant change. |

### Section 35: Inclusive Research and Customer Validation

[Source guidance](Section%2035%3A%20Inclusive%20Research%20and%20Customer%20Validation.md) · **Scenario** Prepare an inclusive customer study of discovery, purchase and recovery.

**Candidate canonical checks** CTL-107, CTL-129, CTL-151. See the [canonical test index](#canonical-test-index) for names and source.

| ID | Desired outcome | Test or research approach |
|---|---|---|
| FTQA-35-01 | Understanding and next action | Ask participants to describe the purpose and next action while completing their own task. |
| FTQA-35-02 | Task completion | Verify the intended order state and separately record independent and chosen-assisted completion. |
| FTQA-35-03 | Recovery | Observe response to a realistic interruption and whether the participant can continue. |
| FTQA-35-04 | Trust and influence | Ask about confidence and unmet expectations, then document participant influence on decisions and subsequent design changes. |

### Section 36: Third-Party Supplier Governance

[Source guidance](Section%2036%3A%20Third-Party%20Supplier%20Governance.md) · **Scenario** Test an integrated retailer journey that crosses payment, authentication, delivery and support suppliers.

**Candidate canonical checks** CTL-071, CTL-091, CTL-092, CTL-122, CTL-129, CTL-151, CTL-197. See the [canonical test index](#canonical-test-index) for names and source.

| ID | Desired outcome | Test or research approach |
|---|---|---|
| FTQA-36-01 | Consistent access | Exercise each provider surface with the supported input, browser and assistive technology. |
| FTQA-36-02 | Understanding and control | Check provider names, actions, state, costs and cancellation or return to the retailer. |
| FTQA-36-03 | Recovery | Simulate a provider error and unavailable third-party service and use the stated support path. |
| FTQA-36-04 | Supplier evidence | Compare supplier claims, versions and limitations with the integrated build, owner, contract and retest record. |

### Section 37: Accessibility Governance Operating Model

[Source guidance](Section%2037%3A%20Accessibility%20Governance%20Operating%20Model.md) · **Scenario** Review a completed programme cycle using synthetic governance records and one current retail journey.

**Candidate canonical checks** CTL-071, CTL-091, CTL-129, CTL-151. See the [canonical test index](#canonical-test-index) for names and source.

| ID | Desired outcome | Test or research approach |
|---|---|---|
| FTQA-37-01 | Ownership and consistency | Trace the journey requirement to product, engineering, supplier and support owners. |
| FTQA-37-02 | Sustained verification | Inspect release, regression and research records across versions and identify stale or missing evidence. |
| FTQA-37-03 | Improvement | Follow a barrier from report through prioritisation, remediation and observed retest. |
| FTQA-37-04 | Accountable trust | Review the release decision, open risks, customer communication and follow-up with the accountable human owner. |

## Canonical test index

The exact numbered entries below are in the pinned [Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/4c4022c9498927ccd922de2d0c675f1d766568a5/Canonical%20Test%20Library.md). Read the source for each requirement and supported behaviour. Use the relationship register for standards attribution.

| ID | Canonical test title |
|---|---|
| CTL-001 | Information Not Conveyed by Colour Alone |
| CTL-002 | Error States Not Conveyed by Colour Alone |
| CTL-004 | Selection State Not Conveyed by Colour Alone |
| CTL-008 | Text Contrast Minimum |
| CTL-014 | Text Resizes to 200 Percent |
| CTL-016 | Layout Reflows Without Horizontal Dependency |
| CTL-018 | No Functional Loss on Resize |
| CTL-034 | Informative Images Have Equivalent Text |
| CTL-035 | Functional Images Describe Action |
| CTL-039 | Visible Rating or Graphic Indicators Have Text Equivalent |
| CTL-044 | Page Title Present |
| CTL-045 | Page Title Describes Primary Content |
| CTL-048 | One Main Landmark Per Page |
| CTL-049 | Major Regions Use Appropriate Landmarks |
| CTL-050 | Landmark Labels Distinguish Similar Regions |
| CTL-052 | Skip Link or Equivalent Bypass Present |
| CTL-053 | Skip Link Focuses Main Content Reliably |
| CTL-054 | Heading Structure Present |
| CTL-056 | Heading Levels Follow Logical Hierarchy |
| CTL-060 | Source Order Matches Intended Reading Order |
| CTL-061 | Tab Order Aligns With Logical Structure |
| CTL-071 | Interactive Elements Have Accessible Names |
| CTL-072 | Visible Labels Exist for Form Inputs |
| CTL-073 | Accessible Name Matches Visible Label |
| CTL-078 | Instructions Associated With Relevant Field |
| CTL-079 | Error Messages Associated With Relevant Field |
| CTL-080 | Group Labels for Related Controls |
| CTL-081 | Control Text Describes Purpose |
| CTL-091 | All Interactive Elements Reachable by Keyboard |
| CTL-092 | All Interactive Elements Operable by Keyboard |
| CTL-094 | No Keyboard Trap |
| CTL-095 | Focus Indicator Always Visible |
| CTL-097 | Focus Order Logical Through Forms |
| CTL-099 | Focus Does Not Move Unexpectedly During Input |
| CTL-100 | Focus Moves to New Context on Open |
| CTL-101 | Focus Returns on Close |
| CTL-102 | Programmatic Focus Uses Appropriate Targets |
| CTL-107 | Alternative Input Method Support |
| CTL-111 | Explicit Submit Control Present |
| CTL-112 | Submission Occurs Only on Explicit Action |
| CTL-113 | Required Fields Indicated Programmatically |
| CTL-116 | Input Format Expectations Communicated |
| CTL-118 | Autocomplete Used for Personal Data Where Appropriate |
| CTL-119 | Related Inputs Grouped Semantically |
| CTL-120 | Radio Groups Operate as One Logical Question |
| CTL-121 | Checkbox Sets Grouped Where They Share a Question |
| CTL-122 | Error Messages Shown When Submission Fails |
| CTL-123 | Error Messages Are Announced to Assistive Technology |
| CTL-124 | Error Message Identifies the Relevant Field |
| CTL-125 | Error Message Explains the Problem |
| CTL-126 | Error Message Tells User How to Fix It |
| CTL-127 | Error Summary Provided for Multiple Errors |
| CTL-128 | Error Summary Supports Navigation to Fields |
| CTL-129 | User Input Preserved After Validation Failure |
| CTL-130 | Validation Does Not Interrupt Every Keystroke Inappropriately |
| CTL-133 | Form Completion Possible by Keyboard Only |
| CTL-134 | Password and Complex Input Assistance Available |
| CTL-135 | Submit Controls Not Inaccessibly Disabled |
| CTL-136 | Link Purpose Understandable in Isolation |
| CTL-144 | Current Navigation State Programmatically Exposed |
| CTL-145 | Search Region Identifiable |
| CTL-146 | Search Suggestions Announced Accessibly |
| CTL-148 | SPA Route Changes Update Focus Position |
| CTL-149 | SPA Route Changes Update History |
| CTL-150 | Route Change Loading State Communicated |
| CTL-151 | Status Messages Announced Without Forced Focus Change |
| CTL-152 | Critical Alerts Perceivable in Multiple Modalities |
| CTL-153 | Notifications Not Overbearing |
| CTL-155 | Dynamic Content Discoverable After Update |
| CTL-156 | Focus Not Stolen by Non-Critical Updates |
| CTL-157 | State Changes Reflected Programmatically |
| CTL-158 | State Change Announced When It Matters |
| CTL-159 | Live Regions Used Appropriately |
| CTL-160 | Update Timing Allows Perception |
| CTL-172 | Modal Dialog Announces Identity and Modality |
| CTL-173 | Modal Dialog Blocks Background Interaction |
| CTL-174 | Modal Dialog Has Accessible Close Method |
| CTL-188 | Card Collections Use List Structure |
| CTL-195 | Rating Displays Express Value in Text |
| CTL-197 | Time Limits Can Be Extended, Disabled, or Adjusted |
| CTL-198 | Timeout Warning Issued Before Expiry |
| CTL-199 | Timeout Consequences Communicated |

## Review and maintenance

When a Fair Trade section changes, review its matrix rows, scenario and variants. Review new QA and ethics revisions before changing traceability. FTQA IDs identify this matrix’s tests and do not replace source canonical identifiers. Where an outcome cannot yet be observed because a build, supplier integration, support configuration, research approval or participants are unavailable, record the prerequisite and owner.
