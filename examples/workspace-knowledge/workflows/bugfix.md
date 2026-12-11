# Fix a Dispatch Planner defect

> [Fictional example](../README.md) · [Shared outcomes](../AGENTS.md#task-outcome)

1. For active production impact, switch to [incident assessment](incident.md). Otherwise reproduce the observed behavior with approved non-production data. If it does not reproduce, stop and request a safe failing case.
2. Trace the failure to the [affected component](../applications/dispatch-planner.md). Stop before editing unless code or a failing test supports the cause.
3. Where supported, capture the failing case through a public interface. Make the smallest authorized local change. Repeat the original case: it must now produce the expected result.
4. Run required project checks and inspect the diff. Report cause, impact, changed files, before/after evidence, check results and residual risk.

## Sources

`EX-INT-01` (defect report), `EX-REPO-01` (component and test notes).

## Last verified

Not applicable. Fictional example.
