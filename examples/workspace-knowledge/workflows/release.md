# Assess release readiness

> **Fictional example.** [Readiness-only](../README.md).

## Scope

Assess a Dispatch Planner release candidate. Publication is **Blocked**: the release checklist, owner, approval and publication method are unknown.

## Steps

1. **Define scope.** Match the candidate revision to included work items and exclusions. Stop with **Blocked** if the revision or scope is unclear.
   **Done when:** each included change has a source and an identified component.
2. **Draft notes.** Describe user-visible changes, known issues and support needs. Stop with **Blocked** on conflicting requirements.
   **Done when:** each claim traces to an included change.
3. **Check readiness.** Compare CI, the [testing standard](../standards/testing.md) and release approvals against the candidate. Stop on failed gates (**Failed**) or missing evidence (**Blocked**).
   **Done when:** the candidate meets every verified requirement.
4. **Report.** Return scope, draft notes, checks and approval gaps using the [status contract](../AGENTS.md).
   **Done when:** the report distinguishes candidate readiness from publication and [deployment readiness](deployment.md).

## Sources

`EX-INT-01` and `EX-REPO-01` — synthetic release planning and CI notes.

## Last verified

Not applicable. Fictional example.
