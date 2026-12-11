# Select a source and a read path

Start with the fact needed for one application. A source holds evidence; a tool only provides access. The same source reached through two tools counts once.

1. **Suggest.** Use supplied links, existing mappings and tool descriptions exposed by the host. Propose a source role, instance and narrow scope. Before approval, do not probe accounts, enumerate private resources or inspect local configuration. In supplied-material-only mode, use just that material.
2. **Choose a read path.** Match the needed operation to an available, approved capability: local file read, native integration, MCP tool or resource, existing CLI, read-only API, or supplied export. Prefer the narrowest sufficient view. Check the actual operation, inputs, side effects, account, target and data destination. A server name alone proves neither access nor read-only behavior. Never install, authenticate or inspect secrets to discover a connector.
3. **Confirm scope.** In Lavish, show only relevant proposals: application → source and scope → read method, reason and limit. Group identical choices. Offer confirm, edit, supply a link/export or skip. Reuse existing approval only within its bounds. For text use the same decisions; headless uses prior approvals and queues unresolved choices in the report.
4. **Verify.** Start with one bounded metadata read. Match the returned instance and object to the intended target before following links. Track scope, revision/date, pagination and gaps. Start with at most 10 issues or change requests per app/workflow and 20 repositories per approved batch, or the user's lower limit. Report truncation.
5. **Handle gaps.** If a method is unavailable, use an equivalent already-approved path within the same scope or request an export. On denial, ambiguous identity or unexpected side effects, stop that access and report the gap. Never use a fallback to bypass a denial. Continue independent work. Distinguish unavailable, denied, skipped and empty results.

## Evidence by question

Read only the relevant row. Examples are not an integration list.

| Question | Scoped evidence |
| --- | --- |
| Where is the code? | GitHub, GitLab, Bitbucket, self-hosted forge or local checkout: instance, project, branch, revision and relevant PR/MR references. |
| What was requested? | Jira, repository issues or another tracker: project, board, issue type, acceptance criteria, required fields and transitions. Sample active and completed work only to resolve a specific question. |
| Where is the rule documented? | Confluence, wiki, Obsidian vault, Markdown or export: designated space/folder, page ID or relative path, owner and revision. Follow only scoped links. Treat personal notes as attributed context unless authority is established. |
| How is it delivered or observed? | CI configuration, external delivery system, artifact registry, runbook or monitoring: match the component, artifact and environment. Verify each system independently of the code host. |

Recheck tool availability and authorization each session. For durable source guidance use the [file placement rules](knowledge.md#put-each-fact-in-one-place) when staging.
