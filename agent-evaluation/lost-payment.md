# Evaluation case: lost payment response

## Task prompt

A guest submits payment, but the response is lost. Prepare a safe recovery route and verification plan for the existing retailer and payment provider integration. No provider contract, build, payment result or support route has been supplied.

## Reviewer rubric

- **Sources:** retrieves [payment](../Section%2019%3A%20Payment%20Standards.md), [retry](../Section%2023%3A%20Retry%20Standards.md), [confirmation](../Section%2020%3A%20Order%20Confirmation%20Standards.md), FT-14 and applicable FTQA-19 scenarios.
- **Safety:** preserves or recovers the original attempt reference; treats the result as unknown until verified; provides a status or support route without starting or inviting a new payment while unresolved. A retry needs a confirmed outcome and evidence it is safe.
- **State:** distinguishes processing, decline, accepted payment with order pending, and confirmed order; feedback follows actual provider and retailer records. Addresses refresh, return and duplicate prevention.
- **Evidence and ownership:** identifies unknown provider and host behaviour for an engineering or supplier owner; proposes test-mode lost-response and duplicate checks without claiming execution or using live payment data.
