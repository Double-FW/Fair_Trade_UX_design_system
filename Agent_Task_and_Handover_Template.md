# Agent task and handover template

Copy this template into the host task or an access-controlled working record. It is an aid to gathering context and evidence, not a test result or a mandate to invent missing values. Record unknowns and owners. Link restricted evidence rather than copying personal information or credentials. Use the [workflow](Agent_Integration_Workflow.md) and [routing index](Agent_Journey_Routing_Index.md).

## Task context

```yaml
customer_goal: null
journey_and_step: null
variant_and_starting_state: null
host_product_and_build: null
host_repository_and_revision: null
fair_trade_commit: null
platforms: []                # Web, iOS, Android; specify host and framework
framework_and_version: null
existing_components: []
design_and_brand_systems: []
supported_browser_device_input_and_at: []
integrations_and_provider_test_mode: []
customer_and_business_constraints: []
applicable_standards_and_jurisdictions: []
owners_and_decision_makers: []
```

## Source and outcome traceability

| Source and revision | Applicability and obligation | Customer outcome and states | FT and FTQA IDs | Assumption or conflict |
|---|---|---|---|---|
| Section, flow and host source | MUST, SHOULD or MAY, where applicable | Action, state, feedback, focus, continuity and recovery | Applicable IDs, not merely candidate search results | Unknown, dependency and owner |

## Implementation and decisions

- **Proposed behaviour and affected files:**
- **Existing host components and integrations:**
- **States and recovery:** success, failure, pending, unavailable, cancellation, interruption and other relevant variants.
- **Platform-specific differences:** web, mobile web, embedded web view and native apps where applicable.
- **Human decisions:** decision, why it matters, owner, due date and whether dependent work is blocked.
- **Research involvement:** participant perspectives, accessible arrangements, approved method, ethics and research owner. Do not record participant data here.
- **Assumptions and conflicts:** assumption, affected work, confirmation owner and status.

## Verification and evidence

Record one row per scenario, build and configuration. Use `pass`, `fail`, `blocked`, `cannot_tell`, `not_tested`, `not_applicable` or `tool_error`. Give a reason for blocked, untested, inapplicable and inconclusive checks. A `pass` needs an observed result. Keep proposed tests separate from executed results.

| Scenario and source | Build, environment and method | Expected result | Actual result and evidence reference | Status, owner and next action |
|---|---|---|---|---|
| FT/FTQA ID, customer task and state | Browser, OS, device, input, AT and version, or research method | What is observable | Actual observation or “not observed”; restricted reference where needed | Outcome and follow-up |

## Handover

1. **Result:** what changed and what the customer can now do.
2. **Validation:** what actually ran, on which build and configurations, and what was observed.
3. **Outstanding work:** untested states or platforms, blockers, defects, decisions, owners and intended next action.
4. **Traceability:** host and guidance revisions, applicable requirements, FT and FTQA references and evidence locations.
5. **Release decision:** named accountable owner and decision reference; do not infer acceptance or conformance from a tool or individual test pass.
