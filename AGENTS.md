# Agent instructions

Fair Trade is an implementation guide for inclusive, audio-first e-commerce. Use it to help customers find products, understand choices and costs, complete a purchase and recover from problems with comparable information, confidence and control across interaction modes.

The repository contains guidance and illustrative code. The host team supplies the application, integrations, supported platforms and evidence of actual customer outcomes.

## Shared terminology and evidence

Use [Double FW terminology and principles](https://github.com/Double-FW/Terminology-and-Principles) for the relevant scoped concept and its source, status and limits. The [foundations glossary](https://github.com/Double-FW/Terminology-and-Principles/blob/d5a7dfc1f12858855e5ddd8edd4f89681f76b73b/glossary/foundations.md) distinguishes comparable experience from equivalent experience; the [experience glossary](https://github.com/Double-FW/Terminology-and-Principles/blob/d5a7dfc1f12858855e5ddd8edd4f89681f76b73b/glossary/experience.md) distinguishes Satisfactory from satisfaction and official WCAG principles. These glossary entries are proposed for owner review; the [principle registry](https://github.com/Double-FW/Terminology-and-Principles/blob/d5a7dfc1f12858855e5ddd8edd4f89681f76b73b/governance/PRINCIPLE_REGISTRY.md) records its principles as in review. Do not extend their approval status. Record the terminology source revision; check for a newer adopted decision before relying on it.

Keep customer, user and research participant roles distinct. Do not infer a person's abilities, diagnosis or preferences from their chosen technology. Separate observations, interpretations and participant accounts, and retain contrary evidence and limitations. Describe the outcome intended across modes rather than assuming screen reader use and sight are mutually exclusive. Apply the relevant host, evidence and human decision processes below.

## Choose the right guidance

Record the customer goal, journey step, variant, host and GitHub commit before working. Start with the [section index](README.md#repository-structure), then read the full relevant sections and their dependencies at that revision. Follow the links in the guidance when an interaction crosses steps or systems.

| Task | Start with | Return |
|---|---|---|
| Design or implement a retail journey | [Implementation principles](Section%202%3A%20Implementation%20Principles.md), then the relevant journey sections in the index. For product discovery, start with [Search](Section%209%3A%20Search%20Standards.md), [Filters](Section%2010%3A%20Filter%20Standards.md) and [Product listings](Section%2013%3A%20Product%20Listing%20Standards.md). For purchase, start with [Basket](Section%2015%3A%20Basket%20Standards.md) and [Checkout](Section%2018%3A%20Checkout%20Flow%20Standards.md) and follow their links through delivery, review, payment and confirmation. | A design or implementation brief with the goal, states, customer actions, behaviour, focus, announcements, recovery, dependencies and acceptance criteria. |
| Verify a design or implementation | The journey standard, [Screen reader test scripts](Section%2026%3A%20Screen%20Reader%20Test%20Scripts.md) and [Acceptance criteria](Section%2027%3A%20Accessibility%20Acceptance%20Criteria.md). Use [Research and optimisation](Section%2028%3A%20Research%20and%20Optimisation%20Requirements.md) and [Customer validation](Section%2035%3A%20Inclusive%20Research%20and%20Customer%20Validation.md) for questions that require research. | An applicable test plan and, when a representative build is available, observations and evidence for that build. |
| Review a standards mapping or public claim | [WCAG 2.2 mapping](Section%2025%3A%20WCAG%202.2%20Mapping.md), [EN 301 549 mapping](Section%2030%3A%20EN%20301%20549%20Mapping.md), [EAA Annex I mapping](Section%2031%3A%20European%20Accessibility%20Act%20Annex%20I%20Mapping.md), [Accessibility statements](Section%2033%3A%20Accessibility%20Statements%20and%20Conformance%20Claims.md) and [Evidence and assurance](Section%2034%3A%20Evidence%2C%20Audit%20and%20Assurance%20Framework.md). | A scoped mapping or draft claim with the applicable baseline, evidence, limitations and reviewer. |
| Review customer communications, supplier evidence or governance | [Customer communications and complaints](Section%2032%3A%20Customer%20Communications%20and%20Complaints%20Standards.md), [Evidence and assurance](Section%2034%3A%20Evidence%2C%20Audit%20and%20Assurance%20Framework.md), [Supplier governance](Section%2036%3A%20Third-Party%20Supplier%20Governance.md) and [Governance operating model](Section%2037%3A%20Accessibility%20Governance%20Operating%20Model.md). | An assessment with each observation attributed to its source and scope, plus open questions and owners. |
| Evaluate an optimisation, recommendation or persuasive design | [Research and optimisation](Section%2028%3A%20Research%20and%20Optimisation%20Requirements.md), [Dark patterns review](Section%2029%3A%20Dark%20Patterns%20and%20Inclusive%20Experience%20Review.md) and [Customer validation](Section%2035%3A%20Inclusive%20Research%20and%20Customer%20Validation.md). | An assessment of customer understanding, choice, control and completion, with a research plan for unresolved questions. |
| Edit repository guidance | The affected numbered section, its related sections and the [section index](README.md#repository-structure). | A focused change, updated references where needed and an account of the checks performed. |

When retrieving excerpts for an agent or MCP server, retain the section number, exact title, source commit and path. Keep each requirement with its applicability, outcomes and acceptance criteria. Keep complete code fences with their state, assumptions and dependencies. Keep examples, test procedures, mappings and actual observations identifiable in the result.

## Connect the whole customer lifecycle

For journeys extending beyond individual retail interactions, consult the [Inclusive customer lifecycle framework](https://github.com/Double-FW/Inclusive_customer_lifecycle_mapping_and_flow) and its [shopping guidance](https://github.com/Double-FW/Inclusive_customer_lifecycle_mapping_and_flow/blob/main/Inclusive_Shopping_and_Fair_Trade_Guidance.md). Use it for awareness, physical or digital handoffs, delivery, use, support, return, renewal and exit, and for functional and emotional outcomes. For delegated actions consult its [agentic shopping guidance](https://github.com/Double-FW/Inclusive_customer_lifecycle_mapping_and_flow/blob/main/Agentic_Shopping_and_Delegation.md) alongside LGIR+S.

Fair Trade remains the source for its own retail implementation requirements and local QA. Select applicable sections and FTQA IDs; record both repository revisions, host scope, evidence, untested needs and ownership. Do not infer that a linked framework establishes implementation, customer outcomes or legal conformance.

## Route email communications

When a retail journey uses sign-in confirmation, verification, one-time codes, password reset, offers, purchase and order messages, delivery, support, refund or cancellation email, read [Double FW's email accessibility guidance](https://github.com/Double-FW/Accessible-Email-Design/blob/main/Email_Accessibility.md) and its repository instructions for the actual task. Preserve essential information in the final message and any supplied plain-text version. Check the delivered message in supported clients and assistive technology and the linked journey, including expiry and recovery where relevant. Distinguish drafts, queued, sent, delivered and resolved states; never put credentials, codes, recipient records or live payment details in examples. Drafting or reviewing a message does not authorise sending it.

## Agent integration resources

For work in a host product, use the [agent integration workflow](Agent_Integration_Workflow.md), [journey routing index](Agent_Journey_Routing_Index.md) and [task and handover template](Agent_Task_and_Handover_Template.md). Check the host's existing instructions and implementation, follow the numbered source requirements, and retain the Fair Trade and host revisions. Use [example maturity guidance](Example_Use_and_Maturity.md) before reusing code. Use the [agent evaluation cases](agent-evaluation/README.md) to assess agent behaviour; a case is not a result until it is run and reviewed.

## Describe the customer experience

Use the [screen reader interaction flows](Screen_Reader_Interaction_Flows.md) to identify applicable actions, states, branches, focus, feedback and recovery. Follow each flow's textual description and links to the numbered requirements and QA matrix; do not treat a diagram, illustrative announcement or platform-neutral flow as a tested implementation. Record platform-specific behaviour and untested states.

- Start with semantic HTML and native controls. Use explicit, persistent labels and progressive enhancement. Document how keyboard, touch and relevant assistive technology can discover and operate the control.
- For each applicable state, describe the customer action, next state, visible and programmatic feedback, focus destination and recovery. Preserve context through dynamic updates. Announce meaningful results without duplicating feedback the interface already exposes.
- Cover the journey beyond the happy path. For checkout, include the effect of a delivery change on the total, validation errors, declined or interrupted payment, retry and order confirmation as applicable. Follow the [Focus management](Section%207%3A%20Focus%20Management%20Standards.md), [Announcement and live region](Section%208%3A%20Announcement%20and%20Live%20Region%20Standards.md), [Error handling](Section%2022%3A%20Error%20Handling%20Standards.md) and [Retry](Section%2023%3A%20Retry%20Standards.md) guidance alongside the journey standard.
- Use framework-independent HTML and vanilla JavaScript in repository examples unless the section calls for a specific framework. Identify simulated integrations and states. In a host implementation, map examples to existing components, routes and services and verify the resulting behaviour.

Use the [outcome-led QA matrix](Fair_Trade_Outcome_Led_QA_Matrix.md) to select relevant section outcomes, scenarios, candidate canonical checks and research methods. Cite FTQA IDs in evidence and keep technical and customer research results attributable to their method and scope.

## Decisions and evidence

Use the [POUR+S interaction acceptance matrix](POURS-interaction-acceptance.md) to select the applicable interaction families and required states. Cite their IDs in the test record. Assess technical outcomes against the applicable baseline and collect Satisfactory outcome evidence separately. Record any unavailable host, assistive technology or participant checks with the reason.

Proceed with a reversible assumption when it supports a useful draft. Record the assumption, what depends on it and who can confirm it. Ask the relevant owner to confirm decisions about supported platforms and assistive technology, customer promises, third-party journeys, data use, the applicable standards baseline, or any release decision or public claim. Pause the dependent action when confirmation is required.

Use an approved test environment, synthetic customer data and payment-provider test credentials for checkout examples or verification. Keep live customer and payment details out of examples and evidence records. Route participant recruitment and data handling through the agreed research process. Use an access-controlled evidence reference where necessary.

Record one row per scenario, build and test configuration.

| Scenario and source | Build and conditions | Expected outcome | Observation and evidence | Status and action |
|---|---|---|---|---|
| Journey, variant and state, source section and commit, acceptance criterion | Build or fixture, OS, browser, input method and assistive technology with versions where applicable | What the customer can understand or do, including relevant feedback, focus and recovery | What was observed and a link or reference to the evidence | Use the status vocabulary below. Record the reason and owner where action remains. |

Use `pass`, `fail`, `blocked`, `cannot_tell`, `not_tested`, `not_applicable` or `tool_error` as defined in the [QA matrix](Fair_Trade_Outcome_Led_QA_Matrix.md#interpretation-and-traceability). Use `pass` only for an observed expected outcome and `fail` for a differing observed outcome. Historical “not run” maps to `not_tested`; “not applicable” maps to `not_applicable`. Record the reason and owner. Without a representative build, return a plan and list missing prerequisites.

Combine semantic and automated checks with appropriate keyboard, desktop and mobile assistive technology, end-to-end and recovery checks. Use inclusive research to evaluate customer understanding, confidence and completion. Keep automated results, expert observations, supplier assertions and customer research attributable to their method, build and conditions. Route release acceptance and public claims to the accountable reviewer with the unresolved evidence gaps.

## Edit and validate this repository

- Use British English. Preserve the numbered `Section N: Title.md` filenames, including their URL-encoded spaces and colons in links. Update the [section index](README.md#repository-structure) and affected references when a section or major reference is added, removed or renamed.
- Keep changes focused. Retain the relevant purpose, design-guide phases, customer journeys, requirements, rationale and customer goals. Where applicable, include contrasting implementation examples, an annotated reference implementation, acceptance criteria, anti-patterns, a test procedure, standards mappings and related sections.
- Use **MUST** for mandatory requirements in this design system, **SHOULD** for recommendations and **MAY** for optional behaviour. Preserve the existing level of obligation unless the task explicitly changes it. Keep design-system requirements, adopted host requirements and external obligations traceable to their respective sources.
- Review the affected mappings and cross-references when behaviour or acceptance criteria change. Preserve relevant applicability and qualifications.
- Validate Markdown rendering, local link destinations, section names and cross-references. If changing an example, check semantic structure, labels and relevant JavaScript or browser behaviour. Execute interaction or assistive technology checks only where a suitable fixture and tools are available, and report what was verified and what remains pending.

## Agentic experience

For agent-assisted product discovery, purchase commitments and recovery, consult the [LGIR+S specification](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/main/SPECIFICATION.md) and relevant Understanding pages. For agentic shopping journeys, examine spending authority, costs, confirmation, stopping and the experience of people affected by the transaction. Preserve Fair Trade requirements and QA evidence. Treat its candidate criteria as draft guidance and distinguish proposed measures from observed results.

## RAG and MCP review package

Use the [RAG review package](RAG%20Server%20Documentation/README.md) for a pinned, reproducible source selection, chunk manifest, task routing and retrieval checks. Default production retrieval is empty until authorised. Use the original committed source and applicable IDs for citations, keep guidance and evidence separate, and follow the existing instructions above. The package does not deploy a server or certify a service.
