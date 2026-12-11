# Agent Skills

A small, open collection of practical skills for AI agents, using the [Agent Skills format](https://agentskills.io/).

## Available skills

| Skill | What it does | Guide |
| --- | --- | --- |
| [workspace-discovery](skills/workspace-discovery/SKILL.md) | Builds, updates, or audits a workspace knowledge base from a user-led interview and approved sources. | [What it discovers and what it creates](readme/workspace-discovery.md) |

## Quick start

Install from the root of the project where you want the skill available. The [`skills` CLI](https://github.com/vercel-labs/skills) requires Node.js 22.20 or later.

```bash
npx skills add p-sternik/agent-skills --skill workspace-discovery --agent opencode
```

Then ask your agent:

> Use workspace-discovery to map the applications and workflows I work with.

The agent interviews you first, confirms the source scope, and proposes a knowledge base. It does not silently scan every accessible repository or apply a draft without approval.

## Install for other agents

Run the command for the agent you use:

```bash
npx skills add p-sternik/agent-skills --skill workspace-discovery --agent claude-code
npx skills add p-sternik/agent-skills --skill workspace-discovery --agent codex
npx skills add p-sternik/agent-skills --skill workspace-discovery --agent github-copilot
npx skills add p-sternik/agent-skills --skill workspace-discovery --agent opencode
```

These are alternatives; run one command. For other supported agents, omit `--agent` to select interactively, or use `--agent '*'` to install to all agent integrations supported by the CLI.

Installation is project-local by default. Run the command from the target project directory. Add `--global` to install for the selected agent across projects:

```bash
npx skills add p-sternik/agent-skills --skill workspace-discovery --agent opencode --global
```

List skills in this repository:

```bash
npx skills add p-sternik/agent-skills --list
```

See the [`skills` CLI documentation](https://github.com/vercel-labs/skills#readme) for current agent identifiers and options. The `template/` directory is a starting point for authors, not an installable skill.

## How workspace discovery works

```mermaid
accTitle: Workspace discovery workflow
accDescr: Interactive build and update work requires review and approval. Audit only reports findings. Headless mode returns a proposal without applying it.
flowchart TD
  request["Request"] --> mode{"Mode"}
  mode -->|"build or update"| interview["Interview and confirm scope"]
  interview --> sources["Inspect approved sources"]
  sources --> draft["Prepare a private Markdown draft"]
  draft --> review["Review the exact revision"]
  review -->|"approved"| apply["Apply approved files"]
  review -->|"not approved"| unchanged["Leave target unchanged"]
  mode -->|"audit"| audit["Inspect scope and report findings only"]
  mode -->|"headless"| headless["Use previously approved scope"]
  headless --> proposal["Return proposal and open questions"]
```

Visual interaction through Lavish AXI is the default. If its local CLI is unavailable, the skill can offer the upstream `npx` runner only after explaining that it may download and execute npm code and obtaining explicit approval. Text mode also requires agreement. See the [full workspace-discovery guide](readme/workspace-discovery.md) for safety details and the proposed output structure.

## Repository layout

| Path | Purpose |
| --- | --- |
| `skills/` | Installable skills and their on-demand references. |
| `template/` | Starter template for a future skill. |
| `readme/` | User guides and authoring documentation. |
| `AGENTS.md` | Instructions for contributors and coding agents. |
| `CONTRIBUTING.md` | Contribution checklist and pull request guidance. |

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) and the [skill authoring guide](readme/authoring.md). Repository documentation and skill instructions are written in English. At runtime, skills default to English and adapt user-facing output to the user's language when clear; explicit language preferences take precedence.

## License

[MIT](LICENSE).
