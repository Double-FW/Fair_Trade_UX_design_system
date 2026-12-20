# Fair Trade UX design system

The Fair Trade UX design system provides practical foundations for inclusive e-commerce experiences. It brings together implementation standards, semantic HTML patterns, JavaScript examples, testing procedures, acceptance criteria, accessibility mappings, and governance guidance.

The system is designed for use by MCP servers and AI-agent-managed design processes, as well as by designers, developers, researchers, testers, and accessibility specialists.

## Purpose

Visual and audio interfaces communicate information in different ways. Fair Trade helps teams create an equivalent, understandable, and controllable customer experience for screen reader users and for people with other access needs.

The design system supports teams to:

- build accessible, semantic e-commerce interfaces;
- provide equivalent context, control, and feedback across interaction modes;
- communicate dynamic changes clearly and predictably;
- test customer journeys with keyboard and screen reader users;
- map implementation decisions to WCAG 2.2, EN 301 549, and the European Accessibility Act; and
- establish evidence, assurance, supplier, and governance practices.

## Repository structure

The repository is organised as a numbered implementation guide:

- **[Section 1: Introduction](Section%201%3A%20Introduction.md)** — purpose, principles, and customer outcomes.
- **[Section 2: Implementation Principles](Section%202%3A%20Implementation%20Principles.md)** — native HTML-first implementation and implementation quality.
- **[Section 3: Semantic Page Architecture](Section%203%3A%20Semantic%20Page%20Architecture.md)** — landmarks, headings, regions, and reading order.
- **[Section 4: Form Architecture Standards](Section%204%3A%20Form%20Architecture%20Standards.md)** — form structure and control relationships.
- **[Section 5: Validation Standards](Section%205%3A%20Validation%20Standards.md)** — understandable errors and validation feedback.
- **[Section 6: Authentication Standards](Section%206%3A%20Authentication%20Standards.md)** — accessible account and sign-in flows.
- **[Section 7: Focus Management Standards](Section%207%3A%20Focus%20Management%20Standards.md)** — focus movement and focus visibility.
- **[Section 8: Announcement and Live Region Standards](Section%208%3A%20Announcement%20and%20Live%20Region%20Standards.md)** — timely, purposeful status updates.
- **[Section 9: Search Standards](Section%209%3A%20Search%20Standards.md)** — search entry, results, and feedback.
- **[Section 10: Filter Standards](Section%2010%3A%20Filter%20Standards.md)** — filter discovery, selection, and update behaviour.
- **[Section 11: Sort Standards](Section%2011%3A%20Sort%20Standards.md)** — sorting controls and result communication.
- **[Section 12: Pagination Standards](Section%2012%3A%20Pagination%20Standards.md)** — navigable pages and position awareness.
- **[Section 13: Product Listing Standards](Section%2013%3A%20Product%20Listing%20Standards.md)** — accessible discovery and list navigation.
- **[Section 14: Product Detail Standards](Section%2014%3A%20Product%20Detail%20Standards.md)** — product information, choices, and actions.
- **[Section 15: Basket Standards](Section%2015%3A%20Basket%20Standards.md)** — basket content, updates, and control.
- **[Section 16: Delivery Selection Standards](Section%2016%3A%20Delivery%20Selection%20Standards.md)** — delivery choices and comparisons.
- **[Section 17: Order Summary Standards](Section%2017%3A%20Order%20Summary%20Standards.md)** — clear cost and order information.
- **[Section 18: Checkout Flow Standards](Section%2018%3A%20Checkout%20Flow%20Standards.md)** — oriented, recoverable checkout journeys.
- **[Section 19: Payment Standards](Section%2019%3A%20Payment%20Standards.md)** — accessible payment fields and confirmation.
- **[Section 20: Order Confirmation Standards](Section%2020%3A%20Order%20Confirmation%20Standards.md)** — confirmation, receipts, and next steps.
- **[Section 21: Loading State Standards](Section%2021%3A%20Loading%20State%20Standards.md)** — progress, wait, and completion states.
- **[Section 22: Error Handling Standards](Section%2022%3A%20Error%20Handling%20Standards.md)** — recoverable system and customer errors.
- **[Section 23: Retry Standards](Section%2023%3A%20Retry%20Standards.md)** — recovery actions and retry behaviour.
- **[Section 24: Session Management Standards](Section%2024%3A%20Session%20Management%20Standards.md)** — timeout, continuity, and session security.
- **[Section 25: WCAG 2.2 Mapping](Section%2025%3A%20WCAG%202.2%20Mapping.md)** — criteria and implementation relationships.
- **[Section 26: Screen Reader Test Scripts](Section%2026%3A%20Screen%20Reader%20Test%20Scripts.md)** — repeatable assistive technology testing.
- **[Section 27: Accessibility Acceptance Criteria](Section%2027%3A%20Accessibility%20Acceptance%20Criteria.md)** — testable delivery requirements.
- **[Section 28: Research and Optimisation Requirements](Section%2028%3A%20Research%20and%20Optimisation%20Requirements.md)** — inclusive research and optimisation.
- **[Section 29: Dark Patterns and Inclusive Experience Review](Section%2029%3A%20Dark%20Patterns%20and%20Inclusive%20Experience%20Review.md)** — misleading, coercive, or exclusionary patterns.
- **[Section 30: EN 301 549 Mapping](Section%2030%3A%20EN%20301%20549%20Mapping.md)** — European digital accessibility requirements.
- **[Section 31: European Accessibility Act Annex I Mapping](Section%2031%3A%20European%20Accessibility%20Act%20Annex%20I%20Mapping.md)** — applicable EU accessibility obligations.
- **[Section 32: Customer Communications and Complaints Standards](Section%2032%3A%20Customer%20Communications%20and%20Complaints%20Standards.md)** — accessible communications and recovery.
- **[Section 33: Accessibility Statements and Conformance Claims](Section%2033%3A%20Accessibility%20Statements%20and%20Conformance%20Claims.md)** — accurate public claims and statements.
- **[Section 34: Evidence, Audit and Assurance Framework](Section%2034%3A%20Evidence%2C%20Audit%20and%20Assurance%20Framework.md)** — evidence, audits, and quality assurance.
- **[Section 35: Inclusive Research and Customer Validation](Section%2035%3A%20Inclusive%20Research%20and%20Customer%20Validation.md)** — representative research and validation.
- **[Section 36: Third-Party Supplier Governance](Section%2036%3A%20Third-Party%20Supplier%20Governance.md)** — accessibility responsibilities across vendors.
- **[Section 37: Accessibility Governance Operating Model](Section%2037%3A%20Accessibility%20Governance%20Operating%20Model.md)** — ownership, process, and operational accountability.

Additional references:

- [Agent integration workflow](Agent_Integration_Workflow.md)
- [Agent journey routing index](Agent_Journey_Routing_Index.md)
- [Agent task and handover template](Agent_Task_and_Handover_Template.md)
- [Example use and maturity](Example_Use_and_Maturity.md)
- [Agent evaluation cases](agent-evaluation/README.md)
- [Audio-First Retail Experiences](Designing%20Audio-First%20Retail%20Experiences.md)
- [Screen reader interaction flows](Screen_Reader_Interaction_Flows.md) — customer actions, decisions, focus, feedback and recovery.
- [HTML Form Elements used for online shopping](HTML%20Form%20Elements%20used%20for%20online%20shopping.md)
- [Platform-specific pattern and component tests](Platform_Testing.md)

## Worked example

Use the [POUR+S interaction acceptance matrix](POURS-interaction-acceptance.md) to define outcomes and evidence for the journey’s supported states and variants.

Follow a [guest shopping journey](worked-guest-shopping-journey.md) across discovery, checkout, interrupted payment and after-sales support.

## Outcome-led QA matrix

Use the [Fair Trade outcome-led QA matrix](Fair_Trade_Outcome_Led_QA_Matrix.md) to connect each section’s customer outcomes to technical checks, assistive-technology testing and ethical participant research. Record results against the actual build and journey.

## Shared terminology and principles

Use the [Double FW terminology and principles framework](https://github.com/Double-FW/Terminology-and-Principles) alongside this retail guidance. Its [foundations glossary](https://github.com/Double-FW/Terminology-and-Principles/blob/d5a7dfc1f12858855e5ddd8edd4f89681f76b73b/glossary/foundations.md) distinguishes **comparable experience** from **equivalent experience**: comparable concerns a fair opportunity to achieve outcomes with appropriate quality, control, dignity and effort; equivalent concerns preserving meaningful value across formats or routes. The glossary wording is proposed for owner review; do not present that status as approved policy. An alternative route is not equivalent solely because it reaches the same endpoint.

People can use vision, speech, touch and assistive technologies in different combinations; screen reader use and sight are not mutually exclusive. Describe the information available across modes and verify the experience in the supported host, rather than treating any group as a uniform benchmark. Preserve the meanings and authority of external standards, and distinguish Fair Trade outcomes, test evidence and authorised conformance claims.

## Using the system

For AI-assisted design, implementation, verification or repository edits, start with [the agent instructions](AGENTS.md).

### Start with semantic HTML

Use native HTML elements and browser behaviour before adding custom controls or framework abstractions. Preserve landmarks, headings, labels, relationships, reading order, keyboard operation, and meaningful focus states.

### Describe outcomes, not only appearance

When using the standards with an AI agent or MCP server, include customer context, journey state, assistive technology requirements, keyboard behaviour, expected announcements, and acceptance criteria—not just visual styling.

### Verify the experience

Validate implementation with:

- keyboard-only interaction;
- screen reader testing;
- mobile assistive technology testing;
- semantic and automated checks;
- customer task and recovery scenarios; and
- the applicable WCAG 2.2, EN 301 549, and legal requirements.

## Connect retail patterns to the whole customer lifecycle

Use Fair Trade to design and verify retail interactions. Use the [Inclusive customer lifecycle framework](https://github.com/Double-FW/Inclusive_customer_lifecycle_mapping_and_flow) alongside it to examine the customer's wider relationship: awareness, choice, delivery, use, support, renewal and exit. Its [shopping guidance](https://github.com/Double-FW/Inclusive_customer_lifecycle_mapping_and_flow/blob/main/Inclusive_Shopping_and_Fair_Trade_Guidance.md) connects customer intentions and emotional experience to Fair Trade patterns. Its [agentic shopping guidance](https://github.com/Double-FW/Inclusive_customer_lifecycle_mapping_and_flow/blob/main/Agentic_Shopping_and_Delegation.md) considers delegated decisions, authority and recovery.

Select the guidance relevant to the actual task and record its revision. The lifecycle resource is complementary guidance; a link does not prove an implementation or customer outcome.

## Related public Double FW guidance

Use these resources when a Fair Trade section needs a broader method or reusable pattern. Keep the Fair Trade requirements, local decisions and evidence tied to the retail journey being assessed.

| Fair Trade sections | Public guidance | When to use it |
|---|---|---|
| 3–8 and 21 | [Design Thinking: multimodal design (draft for review)](https://github.com/Double-FW/Design_Thinking/blob/main/methodology/multimodal-design/meaning-input-output-and-continuity.md) | Keep meaning, state and control available across input and output modes. Coordinate speech, visual feedback and status updates. |
| 4–6 and 17–24 | [Cognitive UX Design](https://github.com/Double-FW/Cognitive-UX-Design) | Reduce memory demands in forms and authentication. Design for review, interruption and recovery. |
| 7 and 9–20 | [Cosmos UX Design](https://github.com/Double-FW/Cosmos-UX-Design) | Find reusable interaction guidance for focus, disclosure, filters, sorting and other web patterns. Apply the retail journey rules in Fair Trade. |
| 25–27 and 34 | [QA Accessibility Testing](https://github.com/Double-FW/QA_Accessibility_Testing) | Turn applicable requirements into a verification plan, combining automated, manual and assistive-technology checks with traceable evidence. |
| 28 and 35 | [Accessibility Demographics](https://github.com/Double-FW/Accessibility_Demographics) | Plan research coverage around functional access needs and record who and which contexts are under-represented. |
| 28, 34 and 35 | [Data Ethics and Disability](https://github.com/Double-FW/Data_Ethics_and_Disability) | Plan what evidence can be collected, who can access it and how long it is retained. |
| 29 | [Deceptive Patterns and Inclusive Experience Evaluation](https://github.com/Double-FW/Deceptive_Patterns_and-Inclusive_Experience_Evaluation) | Review choice, consent, pricing, pressure and barriers to cancellation. |
| 6, 20 and 32 | [Accessible Email Design](https://github.com/Double-FW/Accessible-Email-Design) | Design and verify account access, one-time codes, password resets, offers, receipts, order updates, recovery and customer support email, including the linked journey. |
| 30, 31, 33 and 34 | [European Accessibility Act delivery and evidence](https://github.com/Double-FW/European-Accessibility-Act-EAA-Compliance-Approach) | Track applicable obligations, verify the edition of each technical standard and tie decisions to evidence. |
| 34, 36 and 37 | [Accessibility Programme Runbooks](https://github.com/Double-FW/Accessibility_Programme_Runbooks) | Assign ownership for programme decisions, follow-up and evidence, including work assisted by authorised agents. |

## Checking agent resources

Run `python3 scripts/check_agent_resources.py` to check the maintained agent resource links, fragments, fences and routing IDs. Run `python3 -m unittest discover -s scripts -p 'test_check_agent_resources.py'` to test the checker. Python 3.9 or later is required. The GitHub Actions workflow runs these checks on pull requests and pushes to main. The checks do not verify external links, diagram rendering, example behaviour or accessibility.

## Contributing

Contributions should improve clarity, testability, and inclusive customer outcomes. Keep examples implementation-oriented and explain:

1. the customer action;
2. the expected system behaviour;
3. the expected assistive technology feedback;
4. the related acceptance criteria; and
5. the failure conditions to avoid.

## License

This project is available under the [MIT License](LICENSE).

## Agentic experience guidance

For agent-assisted product discovery, purchase commitments and recovery, use the [LGIR+S Agentic Experience Principles](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles) to consider legibility, governance, interpretation, robustness and satisfactory outcomes. LGIR+S is an editorial draft. Evaluate its relevance and outcomes with people affected by the experience.

## About the author
Gareth Ford Williams is a senior leader in accessibility and inclusive design and co-founder of Double FW Ltd. His work spans accessibility, UX, technical standards, assistive technology and inclusive media. At the BBC, he led accessibility and UX work and chaired standards governance, translating research and policy into practical guidance.

## About Double FW Ltd
Double FW Ltd is a UK accessibility and inclusive design consultancy. It helps organisations build accessibility into strategy, governance, brands, products, content and services. Its public repositories provide practical guidance for people and AI-assisted workflows.

## RAG and MCP review package

Use the [RAG review package](RAG%20Server%20Documentation/README.md) for a pinned, reproducible source selection, chunk manifest, task routing and retrieval checks. Default production retrieval is empty until authorised. Use the original committed source and applicable IDs for citations, keep guidance and evidence separate, and follow the existing instructions above. The package does not deploy a server or certify a service.
