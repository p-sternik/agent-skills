# Workspace Discovery

Workspace Discovery creates and maintains a practical Markdown knowledge base about an engineering workspace: its applications, repositories, responsibilities, systems, workflows, and standards.

The user is the starting point for discovery. The agent interviews the user, confirms which sources and directories are in scope, then checks only relevant approved sources. The result is a proposal, not an automatic scan or an unreviewed policy document.

## When to use it

- Onboard an agent to a workspace with multiple applications or repositories.
- Record confirmed responsibilities, owners, handoffs, and team workflows.
- Document how relevant applications relate to repositories and systems.
- Update existing workspace knowledge after a change.
- Audit a knowledge base for gaps, stale references, conflicts, and unsupported claims.

Do not use it to implement application changes, execute deployments, alter remote systems, or infer permission from repository access.

## What the skill produces

The proposed default target is `./workspace-knowledge`. The example below shows the **possible layout**, not a checklist of files the agent must create:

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
│   ├── implement-pr.md
│   ├── bugfix.md
│   ├── code-review.md
│   ├── deployment.md
│   ├── <app-id>/
│   │   └── <task>-<variant>.md
│   ├── incident.md
│   ├── release.md
│   └── issue-triage.md
├── systems/
│   └── <system-id>.md
└── standards/
    ├── development.md
    ├── security.md
    └── testing.md
```

Every file and subdirectory is conditional. The agent creates a document only when it contains relevant verified knowledge or an operationally important gap that needs to be recorded. It must not create empty boilerplate or invent application names. Actual identifiers replace `<app-id>`.

For a populated, deliberately fictional illustration of this layout, see the [example workspace knowledge base](../examples/workspace-knowledge/README.md). It demonstrates cross-links and uncertainty labels; it is not a real discovery result or approved company guidance.

### File guide

| File or directory | What belongs there | When it is useful |
| --- | --- | --- |
| `AGENTS.md` | Short English entry point: how to navigate, route overlapping tasks in priority order, apply source precedence, and use one shared outcome status (`Completed`, `Blocked`, `Failed`, or `Handed off`). | When enough durable knowledge exists to help future agent sessions. Keep it a map, not a copy of every document. |
| `context.md` | Confirmed organization and team scope, business domains, glossary, relevant systems, and collaboration boundaries. | When organizational context changes how work should be understood. |
| `responsibilities.md` | Confirmed personal and team duties, recurring work, ownership, handoffs, approval authority, and escalation paths. | When the user has described their role or verified team responsibilities. |
| `applications/index.md` | Application identifiers, purpose, confirmed ownership, and one link to each detail page. | When there are relevant applications to map. Keep repository IDs in the linked application page as their single source of truth. |
| `applications/<app-id>.md` | One application's purpose, ownership, architecture, dependencies, environments, build/test references, workflow variants, constraints, and gaps. This is the canonical home for its repository IDs. | For each relevant application with useful confirmed information. One application may span multiple repositories. |
| `workflows/**/*.md` | English agent playbook for a verified process: trigger, inputs, ordered steps, explicit success/failure branches, checks, approvals, outputs, stop conditions, escalation, and sources. Every step has an observable completion condition; blocked or failed gates stop dependent steps. The final report uses the status contract in `AGENTS.md`. | Create shared task playbooks once. Put a meaningful application-specific variant in `workflows/<app-id>/` only when its sequence or gates differ. State whether it replaces or supplements the shared playbook. Mark procedures with unverified operational details as readiness-only. |
| `systems/<system-id>.md` | Optional shared guidance for verified navigation, queries, or access constraints reused across applications. | Do not create a page per provider just to repeat a template. Keep app-specific source links and limits on the application/workflow page. |
| `standards/<topic>.md` | Applicable development, security, or testing policies; enforcement locations; exceptions; owners; and sources. Distinguish mandatory policy from recommendations. | Only when an authoritative standard or its enforcement has been verified. |

### How the documents connect

```mermaid
flowchart TD
accTitle: Workspace knowledge navigation
accDescr: The AGENTS entry point routes agents to relevant context, responsibilities, and the application catalog. Application pages link to applicable workflow, system, and standards guidance.
  entry["AGENTS.md<br/>Navigation and safe-use rules"]
  entry --> context["context.md<br/>Organization and domain"]
  entry --> duties["responsibilities.md<br/>Confirmed responsibilities"]
  entry --> catalog["applications/index.md<br/>Application catalog"]
  catalog --> app["applications/{app-id}.md<br/>Application details"]
  app --> workflow["workflows/*.md<br/>Applicable procedures"]
  app --> system["systems/*.md<br/>Relevant systems"]
  app --> standard["standards/*.md<br/>Verified standards"]
```

An agent should load only the pages relevant to its current task. The index and relative links provide navigation without requiring every document to be loaded at once.

## What each document should say

Use different language rules for interaction and durable knowledge:

- Questions, visual labels, status updates, and reports adapt to the user's language. English is the default when the language is unclear.
- Agent-facing instructions are always in English, regardless of the interview language. This includes `AGENTS.md`, workflow playbooks, and procedural steps embedded in other documents.
- Descriptive knowledge pages may use the selected language. Keep filenames and stable identifiers in English.
- Give each identifier and policy one canonical home. Link to it instead of repeating it in an index, system page, or workflow.
- Separate user-confirmed information from facts independently verified in a source.
- Cite canonical sources near important or high-risk claims. Use paths and revisions for repository evidence, and URLs or stable IDs for external sources.
- State when information was last verified. Do not refresh dates unless verification occurred.
- Mark unknown, unverified, conflicting, or inaccessible information explicitly.
- Preserve existing documents and authoritative quotations in their original language unless translation is approved. Do not present a translation as the canonical policy text.
- Exclude credentials, unnecessary personal data, raw conversation transcripts, customer data, and raw production logs.

The detailed file contracts and update rules are in [`references/knowledge.md`](../skills/workspace-discovery/references/knowledge.md).

## Discovery flow

1. **Interview.** Ask about the user's role, applications, responsibilities, one real workflow, and the goal for the knowledge base. Reuse answers already given.
2. **Agree scope.** Confirm the target directory, source systems, approved repositories or project groups, exclusions, tools, and data handling before accessing private sources.
3. **Map selectively.** Start with metadata. Match local repositories and remote projects using normalized URLs or stable project IDs. Follow relevant links only inside approved scope.
4. **Verify and ask.** Compare user testimony with authoritative technical configuration and policy. Ask about material conflicts or gaps; do not infer ownership or approval from access.
5. **Stage a proposal.** Prepare only useful Markdown files in approved private scratch space. Preserve existing manual content during updates.
6. **Validate and review.** Check links, mappings, evidence, coverage, sensitive data, and a representative read-only walkthrough. In interactive modes, show the exact proposed revision.
7. **Apply only with approval.** Apply only the reviewed files and revision after explicit approval. Otherwise leave the target unchanged.

### Draft review example

The example uses a fictional application. Lavish shows the proposed files and the draft revision before any workspace write. Choose whether to approve that revision or request changes, add the decision, and then select **Send to Agent**.

![Lavish Editor showing draft r1, two proposed files, and unselected options to approve or request changes](images/lavish-review.png)

These screenshots show one possible rendering of the skill's visual workflow in [Lavish Editor](https://github.com/kunchenguid/lavish-axi). The agent generates the actual review UI for each run.

## Modes and interaction

### Work modes

| Mode | Behavior | Changes to the target |
| --- | --- | --- |
| `build` — default | Interview, discover approved sources, and propose a new knowledge base. | Only after explicit approval of the exact draft. |
| `update` | Ask what changed, compare relevant evidence, and propose minimal updates while preserving manual content. | Only after approval; do not delete content merely because a source is inaccessible. |
| `audit` | Inspect only the requested scope and report evidence-backed findings and suggested actions. | Never. Audit is report-only. |

### Interaction modes

- `visual` — default. Uses Lavish AXI for the interview and review.
- `text` — use only when the user explicitly agrees.
- `headless` — only when explicitly requested or scheduled without an operator. Use previously approved scope, do not wait for feedback, and return a proposal plus unanswered questions. Do not apply changes.

## Requirements and safety

- Confirm scope and approval before reading private repositories or connected source systems. Examples include code hosts, trackers and documentation platforms. Visibility is not authorization.
- Use only approved models, tools, and data handling. Read sources; do not execute project code, deploy, change remote systems, commit, or push.
- Do not download or execute package runners such as `npx` without separate explicit approval.
- If the local `lavish-axi` command is missing, the upstream `npx -y lavish-axi` runner is an option. It may download and execute npm package code. Explain this and get approval for this session; approval to use visual interaction or access private data is not enough. Confirm organizational policy allows it.
- If the package runner is unavailable or not approved, ask whether to use an approved local CLI or switch to text. Never change modes silently.
- Lavish AXI is a review interface, not a permission system or secure data boundary. Never publish or share company artifacts. Verify the approved loopback-only setup before rendering private content.
- See the [visual protocol](../skills/workspace-discovery/references/visual.md) for CLI resolution, security controls, and the feedback loop.

## Discovery coverage and limitations

Start with an application name, folder, issue or document. No configuration file is required. Lavish shows proposed sources, read methods and limits for confirmation. After approval, the agent compares manifests, repository guidance and delivery metadata. Correct the suggested component groupings or supply a missing link rather than filling out a technology inventory.

Choose sources by role. GitHub, GitLab, Bitbucket or a private forge may host code; Jira or repository issues may track work; Confluence, Obsidian or an export may supply context. Delivery may live elsewhere. A source can play several roles, and each application can use different instances.

Access depends on the host's available, approved capabilities: local files, native integrations, MCP, existing CLIs, read-only APIs or supplied exports. If a connector is missing, the agent suggests an approved alternative or records a gap. Access denied ends that lookup.

For example, compare [Planner](../examples/workspace-knowledge/applications/dispatch-planner.md) and [Reports](../examples/workspace-knowledge/applications/dispatch-reports.md). Small differences live on the application page. A different sequence gets a targeted link such as `workflows/dispatch-reports/deployment-staging.md`. Only the matching variant is loaded.

A link identifies a candidate, not permission to expand scope. A repository does not necessarily equal one application. Cross-team dependencies remain references unless the user approves expanding the scope.

The skill supplies discovery instructions, not bundled scanners or connectors. The report must disclose inaccessible sources, skipped areas, truncation, and uncertain mappings.

## Example requests

- "Use workspace-discovery to prepare knowledge for the applications I work with."
- "Update the workspace knowledge after our deployment workflow changed."
- "Audit the application map and report broken or unsupported references. Do not change files."
- "Use headless mode and return a proposal with open questions."

## Installation

Install this skill for Claude Code, Codex, GitHub Copilot, OpenCode, or another supported agent using the [repository installation guide](../README.md#install-for-other-agents). The skill uses the Agent Skills format; Lavish AXI is a separate optional runtime tool for visual interaction.

The [fictional workspace example](../examples/workspace-knowledge/README.md) shows task-specific playbooks, cross-links, and explicit unknowns.

## Skill files

[`SKILL.md`](../skills/workspace-discovery/SKILL.md) contains defaults, safeguards, completion criteria, and the reference-routing table. Its [`references/`](../skills/workspace-discovery/references/) directory holds focused instructions for the interview, source discovery, workflows, knowledge generation, review, maintenance, and the visual protocol. The agent loads only the modules needed for the current stage.
