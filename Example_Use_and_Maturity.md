# Example use and maturity

Examples in this repository have different purposes. Before reusing one, read its surrounding section, positive or poor-example label, explanation, dependencies and expected outcome. If it is not explicitly classified, treat its completeness as **unclassified** until the host owner checks it. A label does not mean the example has been tested on every platform or is ready to deploy.

| Label | Meaning | Required work before use |
|---|---|---|
| Standalone demonstration | An example is intended to illustrate an interaction on its own within stated limits. | Verify dependencies and the complete interaction in supported browsers, devices and assistive technology. Replace example data and destinations. |
| Host-integrated example | The example depends on routes, state, services or components supplied by the host. | Connect and verify real integration, validation, state, error and recovery paths in the approved environment. |
| Illustrative fragment | Only part of a control, state or relationship is shown. | Supply the surrounding document, accessible names and relationships, state and behaviour; validate the resulting complete example. |
| Poor example | Deliberately shows an anti-pattern. | Do not use as a solution. Compare with the preferred guidance and explain the failure to reviewers. |
| Unclassified | Completeness or behaviour has not been established. | Inspect context, identify missing dependencies and classify before using it. |

Examples of the existing descriptions: the [page shell](Section%203%3A%20Semantic%20Page%20Architecture.md#page-shell-with-a-bypass-link) and [named modal](Section%207%3A%20Focus%20Management%20Standards.md#named-modal-with-apply-and-cancel) are described as standalone demonstrations; the [form examples](HTML%20Form%20Elements%20used%20for%20online%20shopping.md) identify host integration and a server-returned fragment; numbered sections identify poor implementations. These labels describe intent, not verified execution. Re-check their applicability when sources change.

For an existing unclassified example, maintainers should review the whole example, label and dependencies, assign the correct category near the code and record untested behaviour. Preserve deliberately poor examples and the surrounding explanation. Do not relabel hundreds of blocks automatically from a nearby heading. For native mobile, follow [platform testing](Platform_Testing.md): this repository's web snippets are not native source code.
