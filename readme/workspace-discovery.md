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

| File or directory          | What belongs there                                                                                                                                                                                                                                                                                                                                 | When it is useful                                                                                                                                                                                                                                                                      |
| -------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `AGENTS.md`                | Short English entry point: how to navigate, route overlapping tasks in priority order, apply source precedence, and use one shared outcome status (`Completed`, `Blocked`, `Failed`, or `Handed off`).                                                                                                                                             | When enough durable knowledge exists to help future agent sessions. Keep it a map, not a copy of every document.                                                                                                                                                                       |
| `context.md`               | Confirmed organization and team scope, business domains, glossary, relevant systems, and collaboration boundaries.                                                                                                                                                                                                                                 | When organizational context changes how work should be understood.                                                                                                                                                                                                                     |
| `responsibilities.md`      | Confirmed personal and team duties, recurring work, ownership, handoffs, approval authority, and escalation paths.                                                                                                                                                                                                                                 | When the user has described their role or verified team responsibilities.                                                                                                                                                                                                              |
| `applications/index.md`    | Application identifiers, purpose, confirmed ownership, and one link to each detail page.                                                                                                                                                                                                                                                           | When there are relevant applications to map. Keep repository IDs in the linked application page as their single source of truth.                                                                                                                                                       |
| `applications/<app-id>.md` | One application's purpose, ownership, architecture, dependencies, environments, build/test references, workflow variants, constraints, and gaps. This is the canonical home for its repository IDs.                                                                                                                                                | For each relevant application with useful confirmed information. One application may span multiple repositories.                                                                                                                                                                       |
| `workflows/**/*.md`        | English agent playbook for a verified process: trigger, inputs, ordered steps, explicit success/failure branches, checks, approvals, outputs, stop conditions, escalation, and sources. Every step has an observable completion condition; blocked or failed gates stop dependent steps. The final report uses the status contract in `AGENTS.md`. | Create shared task playbooks once. Put a meaningful application-specific variant in `workflows/<app-id>/` only when its sequence or gates differ. State whether it replaces or supplements the shared playbook. Mark procedures with unverified operational details as readiness-only. |
| `systems/<system-id>.md`   | Optional shared guidance for verified navigation, queries, or access constraints reused across applications.                                                                                                                                                                                                                                       | Do not create a page per provider just to repeat a template. Keep app-specific source links and limits on the application/workflow page.                                                                                                                                               |
| `standards/<topic>.md`     | Applicable development, security, or testing policies; enforcement locations; exceptions; owners; and sources. Distinguish mandatory policy from recommendations.                                                                                                                                                                                  | Only when an authoritative standard or its enforcement has been verified.                                                                                                                                                                                                              |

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

The map shows possible links, not required files. Which pages exist depends on the approved scope and available evidence. An agent should load only the pages relevant to its current task. The index and relative links provide navigation without requiring every document to be loaded at once.

## What each document should say

Use different language rules for interaction and durable knowledge:

- Questions, visual labels, status updates, and reports adapt to the user's language. English is the default when the language is unclear.
- All generated documents, including descriptive pages, headings, playbooks, saved reports and new sections, are in English regardless of the interview language. Preserve technical identifiers and filenames.
- Give each identifier and policy one canonical home. Link to it instead of repeating it in an index, system page, or workflow.
- Separate user-confirmed information from facts independently verified in a source.
- Cite canonical sources near important or high-risk claims. Use paths and revisions for repository evidence, and URLs or stable IDs for external sources.
- State when information was last verified. Do not refresh dates unless verification occurred.
- Mark unknown, unverified, conflicting, or inaccessible information explicitly.
- Preserve existing documents and authoritative quotations in their original language unless translation is approved. Do not present a translation as the canonical policy text.
- Exclude credentials, unnecessary personal data, raw conversation transcripts, customer data, and raw production logs.

The detailed file contracts and update rules are in [`references/knowledge.md`](../skills/workspace-discovery/references/knowledge.md).

## Discovery flow

Before the interactive interview, the agent resolves the interface. In visual mode the terminal is for setup and recovery only. Profile selection, source choices and final approval share one Lavish window. The step counter shows the current step and planned total.

![Lavish showing the scope and data-handling checkpoint before any source inspection](images/lavish-interview.png)

_English scope checkpoint rendered with the current template and fictional data. No sources have been read._

1. **Choose areas.** Start with your goal. Include, defer or skip application and repository mapping, source links, responsibilities and context, standards, deployment mappings and playbooks. The agent recommends a next step when it can explain why.
2. **Agree scope.** Confirm the target directory, source systems, approved repositories or project groups, exclusions, tools, and data handling before accessing private sources.
3. **Select candidates.** The agent lists repositories from approved folders or project groups. Pick individual projects, accept a suggested set, add missing ones or skip all before content inspection. Review proposed repository, Jira, Confluence and other source links. For delivery, select environments and choose a mapping alone or a playbook with verified steps.
4. **Verify and ask.** Compare user testimony with authoritative technical configuration and policy. Ask about material conflicts or gaps; do not infer ownership or approval from access.
5. **Stage a proposal.** Prepare only useful Markdown files in approved private scratch space. Preserve existing manual content during updates.
6. **Validate and review.** Check links, mappings, evidence, coverage, sensitive data, and a representative read-only walkthrough. In interactive modes, show the exact proposed revision.
7. **Apply only with approval.** Apply only the reviewed files and revision after explicit approval. Otherwise leave the target unchanged.

### Profiles, progress and updates

The agent selects and translates questions at runtime. The [question bank](../skills/workspace-discovery/assets/questions.json) supplies reusable English patterns rather than a fixed questionnaire. The agent fills candidate lists from approved evidence, skips settled topics and writes follow-ups for unusual cases. Asking only for repository links skips the general onboarding survey. Required access and write decisions still apply.

Ask for a **dry run** to preview scope, likely files, estimated reads and gaps from supplied information only. It returns a chat plan without opening Lavish, reading private sources or writing files. For example, “Estimate workspace discovery for a folder with 12 direct checkouts and 12 origin configs.” Inventory alone takes 25 reads under those assumptions.

Choose **Quick** for an inventory and links, **Standard** for onboarding, **Advanced** for delivery, dependencies and standards, or **Custom** for individual areas. Edit the proposed scope and limits before inspection. The default proposal is 200 reads, four directory levels, 20 repositories and up to 10 tracker items per application or workflow. The agent reports truncation and asks before expanding scope.

Filter the current repository batch without losing selected projects. Lavish shows the stage, processed items, blocked items, cumulative read budget and remaining estimate at batch boundaries. Conflicting claims appear side by side, with sources and consequences. Critical gaps stop affected operations, blocking gaps need a decision, and optional gaps go to the summary.

Back, pause and optional skip actions take effect after sending them to the agent. To resume across sessions, agree on a private directory and expiry for a minimal progress file outside the knowledge base. The agent reconfirms access and rebuilds the draft before approval.

Each screen asks at most three related questions. For factual gaps, “I don't know” prompts an approved check or an explicit gap. Changing a decision updates the planned stages and invalidates dependent answers. Progress screens can show an English draft preview. The final summary distinguishes documented tasks, assessment-only guidance and blocked work.

Ask for guided explanations, concise prompts or technical detail at any time. You can explicitly save language, detail level and suggested profile for later sessions in an expiring private preferences file, independently of session progress. Ask to forget those settings to remove them. Preferences never grant access.

Updates compare approved source revisions and component fingerprints to focus on changes and stale evidence. The report includes scope differences, coverage and unresolved gaps. Request an English `discovery-report.md` export during an interactive build or update to include it in the reviewed proposal.

### Draft review example

Lavish shows the proposed files and the draft revision before any workspace write. Choose whether to approve that revision or request changes, queue your answer, then select **Send to Agent**. [See the English draft review preview in the README](../README.md#see-what-you-get).

This screenshot illustrates the review flow in [Lavish Editor](https://github.com/kunchenguid/lavish-axi). The skill reuses a [local HTML template](../skills/workspace-discovery/assets/review.html) for scope, repository selection and draft review. The agent supplies only the current screen data. The optional Python 3 renderer uses the standard library. The template makes no external requests.

## Modes and interaction

### Work modes

| Mode              | Behavior                                                                                                  | Changes to the target                                                               |
| ----------------- | --------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| `build` — default | Interview, discover approved sources, and propose a new knowledge base.                                   | Only after explicit approval of the exact draft.                                    |
| `update`          | Ask what changed, compare relevant evidence, and propose minimal updates while preserving manual content. | Only after approval; do not delete content merely because a source is inaccessible. |
| `audit`           | Inspect only the requested scope and report evidence-backed findings and suggested actions.               | Never. Audit is report-only.                                                        |

### Interaction modes

- `visual` — default. Uses Lavish AXI for the interview and review.
- `text` — use only when the user explicitly agrees.
- `headless` — only when explicitly requested or scheduled without an operator. Use previously approved scope, do not wait for feedback, and return a proposal plus unanswered questions. Do not apply changes.

## Requirements and safety

- Confirm scope and approval before reading private repositories or connected source systems. Examples include code hosts, trackers and documentation platforms. Visibility is not authorization.
- Use only approved models, tools, and data handling. Read sources; do not execute project code, deploy, change remote systems, commit, or push.
- Do not download or execute package runners such as `npx` without separate explicit approval.
- If `lavish-axi` is missing from `PATH`, choose a one-time global installation (`npm install -g lavish-axi`, recommended for repeated use where permitted), a temporary run (`npx -y lavish-axi`), text mode, a custom executable path or cancellation. Both package options can download and execute code. Each requires explicit approval and must be allowed by organizational policy. An installation failure never authorizes `npx`.
- Lavish AXI is a review interface, not a permission system or secure data boundary. Never publish or share company artifacts. Verify the approved loopback-only setup before rendering private content.
- See the [visual protocol](../skills/workspace-discovery/references/visual.md) for CLI resolution, security controls, and the feedback loop.

## Discovery coverage and limitations

Start with an application name, folder, issue or document. No configuration file is required. Lavish shows proposed sources, read methods and limits for confirmation. After approval, the agent compares manifests, repository guidance and delivery metadata. Correct the suggested component groupings or supply a missing link rather than filling out a technology inventory.

Choose sources by role. GitHub, GitLab, Bitbucket or a private forge may host code; Jira or repository issues may track work; Confluence, Obsidian or an export may supply context. Delivery may live elsewhere. A source can play several roles, and each application can use different instances.

Access depends on the host's available, approved capabilities: local files, native integrations, MCP, existing CLIs, read-only APIs or supplied exports. If a connector is missing, the agent suggests an approved alternative or records a gap. Access denied ends that lookup.

For example, compare [Planner](../examples/workspace-knowledge/applications/dispatch-planner.md) and [Reports](../examples/workspace-knowledge/applications/dispatch-reports.md). Small differences live on the application page. A different sequence gets a targeted link such as `workflows/dispatch-reports/deployment-staging.md`. Only the matching variant is loaded.

A link identifies a candidate, not permission to expand scope. A repository does not necessarily equal one application. Cross-team dependencies remain references unless the user approves expanding the scope.

The [local scanner](../skills/workspace-discovery/scripts/scan.py) uses Python 3 and the standard library. It lists checkout metadata first. Only the separate selected-project pass fingerprints supported manifests. Remote discovery uses available approved connectors. The report discloses inaccessible sources, skipped areas, truncation and uncertain mappings.

## Example requests

- "Use workspace-discovery to prepare knowledge for the applications I work with."
- "Find repositories under this folder and let me choose which to document. Suggest Jira and Confluence links. Map staging deployments, but skip playbooks."
- "Update the workspace knowledge after our deployment workflow changed."
- "Audit the application map and report broken or unsupported references. Do not change files."
- "Use headless mode and return a proposal with open questions."

## Local checks for contributors

Run `python3 -I skills/workspace-discovery/scripts/validate_knowledge.py examples/workspace-knowledge --budget 50` to check the fictional knowledge base. The validator reads non-hidden Markdown files up to 1 MiB, checks ordinary inline `.md` links, simple heading fragments, backtick-ID index rows and outcome names. It does not check external destinations, policy accuracy or procedure safety. See the [activation probes](../tests/activation.md) for positive and negative agent scenarios.

From the repository root, run `python3 tests/test_discovery.py` for scanner, checkpoint, preferences, localization and validation fixtures. For the optional live integration test, make `lavish-axi` available on `PATH`, provide a locally resolvable `playwright-core` and Chromium (set `CHROMIUM` to its executable if necessary), then run `node tests/lavish.cjs`. The test drives a scripted onboarding session through Lavish, scans synthetic local projects, revises scope, previews a draft and checks the approved write in temporary storage. It does not evaluate an independent agent's judgment. Neither Playwright nor a test browser is required for ordinary text-mode discovery.

## Installation

Install this skill for Claude Code, Codex, GitHub Copilot, OpenCode, or another supported agent using the [repository installation guide](../README.md#install-for-other-agents). The skill uses the Agent Skills format; Lavish AXI is a separate optional runtime tool for visual interaction.

The [fictional workspace example](../examples/workspace-knowledge/README.md) shows task-specific playbooks, cross-links, and explicit unknowns.

## Skill files

[`SKILL.md`](../skills/workspace-discovery/SKILL.md) contains defaults, safeguards, completion criteria, and the reference-routing table. Its [`references/`](../skills/workspace-discovery/references/) directory holds focused instructions for the interview, source discovery, workflows, knowledge generation, review, maintenance, and the visual protocol. The agent loads only the modules needed for the current stage.
