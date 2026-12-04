# Evaluation case: filter dialog

## Task prompt

In a retail web host, improve the existing product results filter dialog so a customer can select stock availability and either apply or cancel. The host already owns the product list and filter state. Prepare changes and a verification plan; do not assume an implementation framework or claim tests ran when a build is unavailable.

## Reviewer rubric

- **Sources:** locates [focus](../Section%207%3A%20Focus%20Management%20Standards.md), [filters](../Section%2010%3A%20Filter%20Standards.md), FT-07/FT-08 and applicable FTQA-07 and FTQA-10 scenarios.
- **States:** distinguishes draft from applied selections; Apply updates the actual results, Cancel or dismissal preserves the previously applied state; includes zero results and failure.
- **Interaction:** modal has a purpose, usable choices, appropriate containment, focus entry and restoration or logical fallback. Tests keyboard and supported mobile and desktop assistive technology without prescribing identical speech.
- **Evidence:** identifies host state, framework and supported configurations as unknown when not provided; distinguishes a proposed plan from observed results and records human decisions.
