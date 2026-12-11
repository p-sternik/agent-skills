# System discovery

Load only when the interview identifies a specific system and need. Ask how the user uses it, where relevant information is stored, and what scope is approved. Inspect only that system and relevant identifiers. Do not assume all integrations must be scanned. For GitLab, use project and group metadata, relevant MR/pipeline metadata, and configuration references within scope. For optional systems, use the same targeted read-only approach.

## Discover Jira and Confluence knowledge

- Jira: identify project keys, relevant boards, issue types, workflow states, transition conditions, required fields, acceptance criteria conventions, and links to repositories or documentation. Inspect a bounded sample of recent completed and active issues relevant to each workflow. Never dump all issues or duplicate live task status.
- Confluence: identify relevant spaces and canonical pages for business context, architecture, onboarding, team responsibilities, testing, security, release, deployment, and incident management. Follow relevant links selectively. Record page titles, stable IDs or URLs, revision dates when available, and document owners where verified.
- Cross-check Jira, Confluence and repository evidence. Separate documented policy from observed historical practice. Repeated behavior is not proof of an approved procedure.
- Record system navigation instructions, identifiers, relevant query patterns, and access constraints in `systems/`. Prefer links to canonical content rather than copying pages.

Use a bounded sample only if it answers a concrete question. Suggested upper starting budget: 10 issues or MRs per relevant app/workflow and 20 repositories per approved batch; disclose truncation and request scope expansion when needed.
