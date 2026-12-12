# Dispatch Reports

> **Fictional example.** See the [example notice](../README.md).

## Scope

The Python batch job exports daily totals from a supplied plan snapshot. Its repository is `FABLE-LABS/dispatch-reports` (simulated project ID). The component lives under `jobs/daily/`.

## Sources and constraints

| Need                                | Source and scope                                                                                                                                                                                                   |
| ----------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Code, acceptance criteria and build | GitHub repository and its linked issue. The project ID is listed above. Use approved repository/issue scope and CI metadata; instance and access method are unknown. A successful build does not prove deployment. |
| Analyst terminology                 | Obsidian note `Operations/Daily totals.md`. Read only from an approved vault folder or supplied export. Vault location is unknown; treat the note as context, not policy.                                          |

If either source is inaccessible, request an approved link or export. Do not enumerate unrelated projects or vault content.

## Select guidance

- **Implement a feature:** use [local implementation](../workflows/implement-pr.md). Keep calculations in the snapshot transformation. Verify totals against a synthetic snapshot, including an empty plan. The planner API merge rule does not apply.
- **Review:** use [code review](../workflows/code-review.md) against the job's repository guidance and linked issue.
- **Deploy to staging:** [batch promotion readiness](../workflows/dispatch-reports/deployment-staging.md) replaces the shared deployment steps. Production delivery and other workflows are unverified.

## Sources

- `EX-BATCH-01` — simulated job manifest, tests and build metadata.
- `EX-NOTES-01` — synthetic interview and note excerpt.

## Last verified

Not applicable. Fictional example.
