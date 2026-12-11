# Example workspace knowledge

> **Fictional example.** This fixture illustrates the shape and writing style of a `workspace-knowledge` output. It was authored for documentation; it was not produced by running a live interview or inspecting real systems.

Every organization, role, application, repository, source ID, workflow, and policy below is invented. No real source was accessed. Do not use this content as operational guidance or copy its claims into a real workspace.

## Included files

```text
workspace-knowledge/
├── AGENTS.md
├── context.md
├── responsibilities.md
├── applications/
│   ├── index.md
│   ├── dispatch-planner.md
│   └── dispatch-reports.md
├── workflows/
│   ├── dispatch-reports/
│   │   └── deployment-staging.md
│   ├── feature-development.md
│   ├── implement-pr.md
│   ├── bugfix.md
│   ├── code-review.md
│   ├── deployment.md
│   ├── incident.md
│   ├── release.md
│   └── issue-triage.md
└── standards/
    └── testing.md
```

Compare [Dispatch Planner](applications/dispatch-planner.md) with [Dispatch Reports](applications/dispatch-reports.md). They use different stacks, source systems and checks. Only Reports staging selects the [batch promotion variant](workflows/dispatch-reports/deployment-staging.md), which replaces the shared deployment steps. Deployment, release and incident documents are readiness-only; none of this sample is approved operational guidance.

The sample has no `systems/` pages: its provider guidance is application-specific, with no verified system-wide access procedure to reuse.

## Evidence labels in this fixture

- `Synthetic interview` means an invented example of user-provided context.
- `Simulated repository evidence` means an invented example of technical documentation or configuration.
- `Simulated policy` means an invented example of an organizational rule.
- `Unknown in example` shows how to leave a material gap open instead of guessing.

These labels do **not** mean any real source was checked or verified.

## Browse the sample

- [Agent entry point](AGENTS.md)
- [Organization context](context.md)
- [Responsibilities](responsibilities.md)
- [Application index](applications/index.md)
- [Dispatch Planner application](applications/dispatch-planner.md)
- [Dispatch Reports application](applications/dispatch-reports.md)
- [Feature development workflow](workflows/feature-development.md)
- [Implement a PR playbook](workflows/implement-pr.md)
- [Bugfix playbook](workflows/bugfix.md)
- [Code review playbook](workflows/code-review.md)
- [Deployment playbook](workflows/deployment.md)
- [Incident playbook](workflows/incident.md)
- [Release playbook](workflows/release.md)
- [Issue triage playbook](workflows/issue-triage.md)
- [Reports staging variant](workflows/dispatch-reports/deployment-staging.md)
- [Testing standard](standards/testing.md)

The sample is under `examples/`, not `skills/`, so it is documentation and is not an installable skill.

## Authoring reference

The concise triggers, ordered steps, completion checks, and progressive disclosure are informed by Matt Pocock's [writing-for-agents](https://github.com/mattpocock/skills/blob/main/skills/productivity/writing-for-agents/SKILL.md), [code-review](https://github.com/mattpocock/skills/blob/main/skills/engineering/code-review/SKILL.md), [TDD](https://github.com/mattpocock/skills/blob/main/skills/engineering/tdd/SKILL.md), and [triage](https://github.com/mattpocock/skills/blob/main/skills/engineering/triage/SKILL.md) skills. Their task-specific procedures are not copied as Fable Freight policy.
