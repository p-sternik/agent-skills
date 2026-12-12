# Capture one workflow

Derive candidate tasks from the user's goal and approved runbooks, CI, tracker history and PRs. Offer relevant playbooks by task and target, with evidence and missing gates. Reuse named choices; let the user add a task or skip the rest.

For each selected task, draft the sequence from available evidence first. Ask only about missing triggers, actors, exceptions, checks or handoffs that matter. If evidence is sparse, ask for one real example. Separate personal duties from team authority. Verify against canonical instructions and configuration. History never grants permission. Document procedures without executing them.

- **Delivery:** distinguish build, publication, release, deployment and promotion. Verify actual jobs, triggers, dependencies, artifacts, protections, approvals, health checks and rollback per environment.
- **Incidents:** verify diagnostic sources, severity rules, ownership, escalation and recovery. Never infer emergency access.

## Routing and outcomes

Write these rules once in the generated `AGENTS.md`. Link only available routes by intent. Prioritize active incident response over bugfixes. Distinguish planning, implementation, review and delivery. Use triage for classification or unclear intent, not missing inputs to a known task.

Resolve each application, component and relevant environment separately. Ask for the missing distinction. Never borrow another target's commands or permissions. Stop on policy conflicts.

Return one status with evidence and next action, even on early exit. Stop dependent actions at unmet gates.

- `Completed`: requested criteria met. Findings can complete a review.
- `Blocked`: missing input, safe reproduction, access, owner, approval or other prerequisite.
- `Failed`: attempted action or required check failed, or attempted work misses acceptance criteria.
- `Handed off`: a named, verified owner accepted an authorized transfer. Pending transfer is `Blocked`.

## Playbooks

Write one English `workflows/<task>.md` per distinct process. Lead with trigger and outcome. Order verified inputs, actors, actions, checks, approvals and escalation. Put observable success and exceptional branches beside the action. Use the shared outcomes instead of repeating status definitions, stop lists or a fixed step template. End with the specific deliverable or handoff.

Keep short differences on the application page. For a distinct sequence, approval or recovery path, link `workflows/<app-id>/<task>-<variant>.md` from the exact target. Say whether it replaces the procedure or supplements a named step.

Mark missing operational details `Unknown`. If execution depends on them, provide readiness checks only. Name what blocks execution; completing an assessment does not authorize action.
