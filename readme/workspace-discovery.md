# Workspace Discovery

Build and maintain a workspace knowledge base covering applications, repositories, responsibilities, systems, and workflows.

Discovery starts with a user-led interview. The agent inspects relevant sources only after scope approval. It does not automatically scan every accessible project.

## When to use

- Onboarding an agent into a multi-application workspace.
- Documenting responsibilities and actual team workflows.
- Updating an existing knowledge base.
- Auditing gaps, inconsistencies, and outdated information.

This skill does not execute deployments, change remote systems, or implement tasks in discovered repositories.

## Modes

| Mode | Behavior |
| --- | --- |
| `build` — default | Proposes a new knowledge base. Writing to the target requires approval of the exact revision. |
| `update` | Proposes changes to selected sections of existing knowledge, preserving manually maintained content. |
| `audit` | Returns findings and proposals without changing the target knowledge base. |

Interaction is a separate setting:

- `visual` — default interview and review in Lavish AXI.
- `text` — text interaction only with user agreement.
- `headless` — only when explicitly requested or scheduled without an operator; returns a proposal and open questions without applying changes.

## Requirements and safety

- Visual mode requires an approved Lavish AXI environment. The skill does not install it automatically.
- Private repository, Jira, Confluence, and GitLab access requires confirmed scope and approved tools and data handling.
- Not every integration is required. The agent uses only sources needed for the current topic and discloses access gaps.
- Working artifacts stay in approved private scratch space. Public sharing of company artifacts is prohibited.
- An unavailable visual interface does not authorize an automatic switch to text interaction.

See the [visual protocol](../skills/workspace-discovery/references/visual.md) for detailed interface and security requirements. These are execution instructions, not a claim that the integration has been tested in this repository.

## Example requests

- "Use workspace-discovery to prepare a knowledge base for the applications I work with."
- "Update the knowledge base after a change to the application release process."
- "Audit the existing knowledge base without changing target files."

The agent confirms scope, sources, and the target directory. The proposed default location is `./workspace-knowledge`.

## Discovery coverage

Within approved scope, the skill instructs the agent to discover local repository roots and available remote projects, match repositories using remote URLs or project IDs, and inspect relevant links in repository documentation, Jira, and Confluence.

Links identify candidates, not permission to access additional systems. Cross-team dependencies remain references unless scope expansion is approved. A repository does not necessarily correspond to one application.

Discovery currently relies on the agent's available read-only tools. No bundled scanner or guaranteed integration is provided. Missing access and uncertain mappings must be reported.

## Output

The knowledge base consists of Markdown files: an `AGENTS.md` entry point, context, responsibilities, and relevant application, workflow, system, and standards pages. Only useful documents are generated. Facts include source references, and uncertainty remains explicit.

English is the default output language. Questions and new documents automatically adapt to the user's language when clear; explicit language preferences take precedence. Existing documents are not translated without approval.

## Skill organization

[SKILL.md](../skills/workspace-discovery/SKILL.md) contains defaults, safeguards, and the module routing table. Files in `references/` describe individual stages. The agent reads them selectively, not all at the start of a task.
