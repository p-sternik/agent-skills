# Review a proposed change

> [Fictional example](../README.md) · [Shared outcomes](../AGENTS.md#task-outcome)

1. Pin the base, changed revision or working tree, and in-scope diff. Ask for missing references before reviewing. Keep the review read-only.
2. **Standards:** compare each changed behavior, error path and test with repository rules and the [target application's guidance](../applications/index.md). Cite the relevant rule.
3. **Spec:** compare the same change with the originating request. Flag missing, incorrect or unrequested behavior. If no spec exists, mark this axis unevaluated; retain Standards findings.
4. Return separate results for both axes. For each finding give file/line, evidence, impact and fix. Use documented severity labels only. Separate questions and coverage gaps from defects. Missing required access blocks the affected review; findings alone do not.

## Sources

`EX-REPO-01`, `EX-BATCH-01` (repository notes), `EX-POLICY-01` (Planner testing).

## Last verified

Not applicable. Fictional example.
