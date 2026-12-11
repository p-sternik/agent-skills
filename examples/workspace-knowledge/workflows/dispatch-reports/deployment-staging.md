# Assess batch promotion to staging

> **Fictional example.** [Readiness-only](../../README.md).

## Scope

For [Dispatch Reports](../../applications/dispatch-reports.md) staging only, assess promotion of a built batch artifact into an external scheduler. This replaces the shared deployment procedure.

## Steps

1. **Match the artifact.** Compare the release revision and digest with the scheduler's staging candidate. If either record is missing, report **Blocked**. A confirmed mismatch means **Failed**. Stop in either case.
   **Done when:** revision and digest match across both records.
2. **Check the schedule.** Compare the candidate's output location and next run with the approved staging window. Stop on a mismatch (**Failed**) or missing evidence (**Blocked**).
   **Done when:** both match the staging plan.
3. **Report readiness.** The promotion approver and scheduler recovery procedure are unknown. Return the evidence and gaps using the [status contract](../../AGENTS.md). Execution is **Blocked**.
   **Done when:** the assessment identifies the missing approvals and recovery evidence without changing the schedule.

## Sources

`EX-BATCH-01` — simulated build and scheduler handoff notes.

## Last verified

Not applicable. Fictional example.
