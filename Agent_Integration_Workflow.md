# Agent integration workflow

Use this workflow to apply Fair Trade guidance to a real retail product or to prepare an implementation brief. Start with the person's goal and the host product's context. The [journey routing index](Agent_Journey_Routing_Index.md) finds likely sources; read the complete relevant requirements and follow their dependencies. Complete the [task and handover template](Agent_Task_and_Handover_Template.md) as evidence becomes available.

## 1. Understand the host and scope

Record the customer goal and journey, starting and desired states, host product and revision, target platforms, framework, existing components, branding, integrations, supported inputs and assistive technologies. Identify the task owner and scope. Review relevant host instructions, components and routes before making changes. Record the Fair Trade source commit and applicable jurisdiction or baseline if supplied. Do not assume an unspecified platform, payment promise or support commitment.

If an unknown does not prevent a useful draft, state a reversible assumption and who should confirm it. If it determines a dependent implementation or release decision, leave that part blocked and continue independent work. Use an approved test environment, synthetic data and test payment credentials; never send live credentials, customer data or payment details into examples, reports or third-party validation tools.

## 2. Retrieve and reconcile guidance

1. Select the task in the [routing index](Agent_Journey_Routing_Index.md), then read the linked numbered sections in full and follow their dependencies. Retrieve the appropriate [interaction flow](Screen_Reader_Interaction_Flows.md), [POUR+S outcomes](POURS-interaction-acceptance.md), [QA scenarios](Fair_Trade_Outcome_Led_QA_Matrix.md) and [platform tests](Platform_Testing.md).
2. Keep each MUST, SHOULD and MAY with its source, applicability and scope. Distinguish design-system guidance, host decisions and actual external obligations. Record conflicts and missing destinations for human review; do not invent a requirement or silently choose a weaker one.
3. Identify existing patterns and facilities in the host before choosing an implementation. Web HTML, ARIA and JavaScript examples do not constitute native iOS or Android code. Use native platform controls and integrations where appropriate and check the actual support matrix.
4. Treat examples according to [Example use and maturity](Example_Use_and_Maturity.md). A fragment, integration point, anti-pattern or untested demonstration is not a production-ready component.

## 3. Prepare the implementation brief

Describe customer actions, entry points, variants and transitions. For each applicable state include visible and programmatic information, semantic role and state, input operation, keyboard focus, screen reader reading or accessibility focus as relevant, updates, preserved data and recovery. Cover empty, unavailable, pending, error, cancelled, interrupted and success states as applicable. Avoid prescribing identical screen reader phrasing across platforms.

Trace each outcome to the relevant source, FT ID and candidate FTQA IDs. Identify necessary design, technical and research evidence. If the task includes checkout, follow the order and payment records: an unresolved attempt must not invite or initiate a new payment. Do not treat an authorised payment as a confirmed order until the order is recorded.

## 4. Human decisions and participant involvement

| Point | Agent contribution | Human contribution |
|---|---|---|
| Scope and design | Prepare options, known constraints and assumptions. | Product or design owner confirms the intended experience, customer promises and trade-offs. |
| Integration | Identify dependencies and propose host changes. | Engineering or supplier owner confirms actual provider contracts and state transitions. |
| Accessibility and research | Prepare test and research plans, with methods and prerequisites. | Accessibility specialists review the interaction; a research owner plans ethical participation and access arrangements with affected people. |
| Release and public claims | Summarise observed evidence, gaps and remaining barriers. | Accountable owner makes release, risk and conformance decisions. |

Engage disabled and neurodivergent people through the approved research process. Offer appropriate access arrangements and compensation, minimise collection and separately control personal information and evidence. Participant testing informs understanding, confidence, choice and satisfaction. Do not infer these from an automated check or a technical pass.

## 5. Implement and verify

Reuse appropriate host components and follow the approved design system and framework. Implement only the authorised scope. Check each transition against the service's actual data and integration state. Where no representative build or supported configuration exists, provide a verification plan and mark checks untested rather than claiming success.

Run relevant automated checks, keyboard and touch tests, manual and supported desktop and mobile assistive technology tests. Check semantics, names, roles, states, values, focus, announcements, visual feedback and recovery. Use synthetic data for complete journeys, including provider failure, retry and return. Compare observed outcomes to the mapped FTQA rows; record the tool and version, build, environment, method, expected and actual result and restricted evidence reference.

Use **pass**, **fail**, **blocked**, **cannot_tell**, **not_tested**, **not_applicable** and **tool_error** as defined by the [QA matrix](Fair_Trade_Outcome_Led_QA_Matrix.md#interpretation-and-traceability). A historical “not run” maps to `not_tested`; “not applicable” maps to `not_applicable`. Preserve the reason, owner and prerequisite. A result in one platform does not establish a result in another. A row, tool pass or participant result does not by itself establish service or WCAG conformance.

## 6. Handover and maintenance

Deliver a short implementation summary, scoped files and build, source revisions, mapped requirements and tests, actual results, remaining issues, assumptions, decisions and owners. Clearly separate observed results from planned checks. Give the product owner enough information to review trade-offs and decide next steps without exposing participant data.

When Fair Trade guidance changes, recheck the affected source, flow, FT and FTQA mappings, routing index, template and evaluation cases. The QA matrix's recorded source baseline is historical provenance, not proof it reflects every later edit. Review affected rows and dependencies against the selected commit; record unresolved differences instead of silently moving the baseline or asserting freshness.
