# Assess deployment readiness

> **Fictional example.** [Readiness-only](../README.md).

## Scope

Use for a [Dispatch Planner](../applications/dispatch-planner.md) deployment request. Assess each component separately. Execution is **Blocked**: the target environments, downstream jobs, approvers and rollback paths are unverified.

## Steps

1. **Identify the candidate.** Match the requested component, environment, revision and CI artifact. Stop with **Blocked** for missing inputs or **Failed** for a confirmed artifact mismatch.
   **Done when:** one artifact matches the requested revision and target component.
2. **Check evidence.** Compare release status, required tests, environment protections, approvals, rollback and health checks with the target runbook. Stop on failed checks (**Failed**) or missing required evidence (**Blocked**).
   **Done when:** each prerequisite has passing evidence for that target.
3. **Report.** Return the candidate, evidence and remaining gaps using the [status contract](../AGENTS.md). If active impact is reported, follow [incident assessment](incident.md).
   **Done when:** the assessment distinguishes build success from deployment evidence.

## Sources

`EX-OPS-01` and `EX-REPO-01` — simulated readiness and CI notes.

## Last verified

Not applicable. Fictional example.
