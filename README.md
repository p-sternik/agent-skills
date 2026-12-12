# ![Agent Skills](readme/images/agent-skills-terminal.svg)

[![CI status](https://github.com/p-sternik/agent-skills/actions/workflows/ci.yml/badge.svg?branch=main&event=push)](https://github.com/p-sternik/agent-skills/actions/workflows/ci.yml?query=branch%3Amain+event%3Apush)
[![Latest release](https://img.shields.io/github/v/release/p-sternik/agent-skills?label=release)](https://github.com/p-sternik/agent-skills/releases/latest)

**Turn what your team knows into a Markdown guide your coding agent can use.**

[workspace-discovery](skills/workspace-discovery/SKILL.md) helps an agent learn which applications you work on, where the code lives, and how tasks are done. It starts with your goals, checks only approved sources, and lets you review the draft before it writes anything to your workspace.

[Quick start](#quick-start) · [See the output](#see-what-you-get) · [Full guide](readme/workspace-discovery.md)

## Quick start

1. **Install in your project.** The [`skills` CLI](https://github.com/vercel-labs/skills) requires Node.js 22.20 or later. This example uses OpenCode:

   ```bash
   npx skills add p-sternik/agent-skills --skill workspace-discovery --agent opencode
   ```

2. **Ask your agent.**

   > Use workspace-discovery to map the applications and workflows I work with.

   Visual mode uses an approved local Lavish AXI CLI by default. To start in chat without Lavish, add **in text mode** to your request. If the CLI is missing, the agent asks how to proceed. It does not install or run the Lavish package without explicit permission.

3. **Choose sources and review the draft.** For a build or update, confirm what the agent may read, then review the proposed files. Only the exact revision you approve can be applied.

## See what you get

The default destination is `./workspace-knowledge`. A typical result is a short `AGENTS.md` that points to application pages and task playbooks. The skill creates only pages supported by evidence or needed to record an important gap. [Browse a fictional knowledge base](examples/workspace-knowledge/README.md).

![Lavish showing draft r1 for Dispatch Reports, a proposed Markdown file, and unselected approval options](readme/images/lavish-review.png)

_English preview rendered with the skill’s current Lavish template and fictional data. [See the interview and scope screen](readme/workspace-discovery.md#discovery-flow)._

## How workspace discovery works

```mermaid
flowchart TD
accTitle: Interactive workspace discovery workflow
accDescr: Build or update reads approved sources, stages a draft, and asks for approval of the exact revision. Changes return to draft review. Audit only reports findings.
  request["Choose what you need"] -->|Build or update| scope["Agree what to inspect"]
  scope --> sources["Check approved sources"]
  sources --> draft["Prepare and validate draft"]
  draft --> review{"Review exact revision"}
  review -->|Request changes| draft
  review -->|Approve| apply["Apply approved files"]
  review -->|Decline or cancel| unchanged["Leave target unchanged"]
  request -->|Audit| audit["Check approved scope and report findings"]
```

**Visual and text** are two ways to interact with the skill. **Headless** runs use previous approvals only: audit returns findings, while build or update returns a proposal and open questions. Headless never applies changes. A **dry run** estimates scope and effort from what you provide, without reading private sources or writing files.

## Install for other agents

Pick one of these agent IDs: `claude-code`, `codex`, `github-copilot`, or `opencode`. Replace the final argument in the [Quick start](#quick-start), or omit `--agent` to choose interactively. To install for the selected agent across projects, add `--global`. To list skills without installing, run:

```bash
npx skills add p-sternik/agent-skills --list
```

See the [`skills` CLI documentation](https://github.com/vercel-labs/skills#readme) for other supported agents and options.

## Repository layout

| Path                     | Purpose                                            |
| ------------------------ | -------------------------------------------------- |
| [`skills/`](skills/)     | Installable skills and their on-demand references. |
| [`examples/`](examples/) | Fictional output; not installed as a skill.        |
| [`readme/`](readme/)     | User guides and authoring documentation.           |
| [`template/`](template/) | Authoring starter; not an installable skill.       |

## Contributing

See the [local checks and release process](CONTRIBUTING.md), [authoring guide](readme/authoring.md), [glossary](GLOSSARY.md), and [changelog](CHANGELOG.md). The skill uses the [Agent Skills format](https://agentskills.io/). The conversation follows the user's language; generated documents are in English.

## License

[MIT](LICENSE).
