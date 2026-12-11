# Operations Platform

> [Fictional example](README.md). Grants no permissions.

Resolve each target via the [application index](applications/index.md). Read only its component and environment guidance. Ask if ambiguous. Use explicit replacements instead of shared steps; report unsupported tasks. For domain terms see [context](context.md); for ownership see [responsibilities](responsibilities.md).

## Route by requested outcome

First match within the application's scope:

1. Active production diagnosis or recovery → [incident](workflows/incident.md), before ordinary fixes.
2. Review a diff or PR → [code review](workflows/code-review.md).
3. Prepare a candidate → [release](workflows/release.md); promote an artifact → [deployment](workflows/deployment.md).
4. Correct a defect → [bugfix](workflows/bugfix.md); implement a feature or assigned PR → [local implementation](workflows/implement-pr.md).
5. Plan or coordinate a feature → [feature development](workflows/feature-development.md).
6. Classify a request or resolve unclear intent → [triage](workflows/issue-triage.md). A ticket ID alone never selects triage.

## Task outcome

Stop dependent actions at unmet prerequisites. Report evidence, next action and one status, including on early exit:

- **Blocked** — missing input, safe reproduction, permission, required evidence or accepted transfer. Name the gap.
- **Failed** — attempted work misses acceptance criteria or a required check fails.
- **Handed off** — a verified owner accepted the transfer through an authorized channel.
- **Completed** — requested criteria met. Findings can complete a review; readiness checks never constitute execution.

## Authority

Follow policy and repository instructions. Verify current configuration for behavior and canonical docs for business rules. Treat testimony as attributed evidence. Surface conflicts; stop on unsafe ambiguity.

Check the approved instance and read capability. If unavailable, use an approved equivalent or request an export. Stop on denial. Keep credentials out. Edits and external actions require authorization.

## Sources

`EX-INT-01` (synthetic interview), `EX-REPO-01` (simulated documentation).

## Last verified

Not applicable. Fictional example.
