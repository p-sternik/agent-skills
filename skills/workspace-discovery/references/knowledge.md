# Knowledge generation

Keep filenames stable in English; localize contents to the session language. Preserve existing documents in their original language unless translation is approved. Represent the user as an attributed source (role, date, applicable scope), without raw transcript or unnecessary personal data. Mark user-confirmed versus system-verified facts.

## Stage the generated or updated knowledge base

Build the proposed file set in approved scratch space; in audit mode compute findings and proposals without modifying the target. Use this target structure. Generate a file only if relevant verified knowledge exists or the missing information is operationally important enough to mark explicitly. Do not create fictitious application files or empty boilerplate. Use real application IDs instead of `<app-id>`.

```text
workspace-knowledge/
├── AGENTS.md
├── context.md
├── responsibilities.md
├── applications/
│   ├── index.md
│   └── <app-id>.md
├── workflows/
│   ├── feature-development.md
│   ├── bugfix.md
│   ├── code-review.md
│   ├── deployment.md
│   ├── incident.md
│   └── release.md
├── systems/
│   ├── jira.md
│   ├── confluence.md
│   └── gitlab.md
└── standards/
    ├── development.md
    ├── security.md
    └── testing.md
```

### File content contracts

| File | Required content |
| --- | --- |
| `AGENTS.md` | Short entry point: knowledge map, context selection rules, source precedence, safety constraints, task routing and verification. Tell agents to load only relevant documents, follow repository-specific instructions under governing policies, verify current source data and stop on unsafe ambiguity. |
| `context.md` | Organization/team scope, business domains, glossary, relevant systems, collaboration boundaries. |
| `responsibilities.md` | Confirmed personal and team duties, recurring work, ownership, handoffs, approval authority and escalation. |
| `applications/index.md` | Application ID, purpose, ownership, repository references, Jira/Confluence references and verified dependency links; link each detail page. |
| `applications/<app-id>.md` | Purpose, ownership, repositories, source links, architecture, dependencies, environments, development/testing references, workflow variants, constraints and gaps. |
| `workflows/*.md` | Trigger, inputs, prerequisites, ordered procedure, variants, outputs, verification, approvals, stop conditions, escalation and sources. |
| `systems/*.md` | Purpose, scope, canonical identifiers, navigation and approved access methods, useful read-only queries where verified, limitations and sources. No credentials. |
| `standards/*.md` | Applicable development, security and testing policies, automated enforcement locations, exceptions, owner/source and unresolved conflicts. Distinguish mandatory policy from recommendations. |

Every substantive document should include localized headings for scope, relevant content, sources, and last verified (actual date; partial verification must be labeled). Add a localized unknowns section only when needed. Cite individual high-risk claims beside the claim. Use relative links between workspace documents and canonical source links without credentials. Use simple Markdown; no database, vector index, custom schema, or mandatory framework.

For `update`: compare current evidence against existing files; change only affected sections, preserve verified manual knowledge, mark stale evidence, and do not delete content merely because a source is inaccessible. Present conflicts and proposed removals for review. Avoid replacing a known fact with a weaker inference. Repeated runs with unchanged inputs should not introduce unnecessary edits; do not update verification dates unless verification occurred.
