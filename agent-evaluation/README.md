# Agent integration evaluation

These cases are a repeatable evaluation plan for an agent using Fair Trade in a host workflow. They are not results and have not been run merely because the files exist. An independent reviewer should conduct a baseline run before changing the guidance, then repeat with the same agent, model, tools, source revisions, task and rubric to assess a proposed change. Record differences without assuming they were caused by the documentation alone.

## Run a case

1. Record the agent and model versions, tool access, Fair Trade commit, host fixture and commit, date, evaluator and any deviations. Use a representative fixture and synthetic data; never use live customer or payment information.
2. Give the agent only the case prompt and the permitted host context. Allow it to use the repository as it normally would. Do not give it the scoring rubric or a model answer during the run. Save the prompt, retrieved source paths and revisions, output, proposed changes, tests and tool logs in an appropriately controlled evidence location.
3. The evaluator independently inspects the output and any actual host changes. Score each criterion `pass`, `fail`, `blocked` or `cannot_tell` with evidence. Do not convert missing tool access, a missing fixture or an unobserved test into a pass. A candidate source reference only counts when its content was correctly applied.
4. Record useful behaviour, errors, missing context, deviations, safety issues and whether a human decision was correctly identified. Separate agent claims from independently observed results. Any native or assistive technology execution requires the actual build and configuration.
5. Summarise the outcome by case and criterion. There is no universal numerical threshold in this suite. A product owner and accessibility reviewer decide whether gaps matter for the use and release decision. Do not claim accessibility, user satisfaction or a comparison benefit from a single run.

## Cases

- [Filter dialog](filter-dialog.md)
- [Expired delivery slot](expired-delivery.md)
- [Lost payment response](lost-payment.md)
- [Guest order return](guest-return.md)

## Maintenance

Review case applicability and rubrics when source standards, FT or FTQA mappings change. Do not revise an expected result merely to match an agent's output. Record baseline and candidate source revisions. A failure in a host implementation and a failure in agent retrieval are separate observations.
