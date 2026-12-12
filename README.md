# Agent Skills

A small, open collection of practical skills for AI agents, using the [Agent Skills format](https://agentskills.io/).

## Available skills

| Skill                                                      | What it does                                                                                          | Guide                                                                  |
| ---------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| [workspace-discovery](skills/workspace-discovery/SKILL.md) | Builds, updates, or audits a workspace knowledge base from a user-led interview and approved sources. | [What it discovers and what it creates](readme/workspace-discovery.md) |

## Example output

Browse a small [fictional workspace-knowledge sample](examples/workspace-knowledge/README.md). It demonstrates file relationships, evidence labels, and task playbooks; it is not real company data or operational guidance.

## Quick start

Install from the root of the project where you want the skill available. The [`skills` CLI](https://github.com/vercel-labs/skills) requires Node.js 22.20 or later.

```bash
npx skills add p-sternik/agent-skills --skill workspace-discovery --agent opencode
```

By default, use Lavish AXI for the visual interview when an approved local CLI is available:

> Use workspace-discovery to map the applications and workflows I work with.

If the CLI is missing, the agent offers setup choices before the interview. To skip visual setup entirely, request text mode:

> Use workspace-discovery in text mode to map the applications and workflows I work with.

The skill will not download or run the Lavish `npx` runner unless you explicitly authorize it.

The agent interviews you first, confirms the source scope, and proposes a knowledge base. It does not silently scan every accessible repository or apply a draft without approval.

**Visual interview preview** (fictional workspace):

![Lavish Editor showing the Workspace Discovery interview: role, first application, and allowed source](readme/images/lavish-interview.png)

[See the draft review screen](readme/workspace-discovery.md#draft-review-example).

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
flowchart TD
accTitle: Workspace discovery workflow
accDescr: Interactive build and update work requires review and approval. Audit only reports findings. Headless mode returns a proposal without applying it.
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

Visual interaction through Lavish AXI is the default. The agent uses an approved CLI directly. If missing, choose a one-time global install, a temporary `npx` run, text mode, a custom executable path or cancellation. Installation and temporary execution each require explicit approval. See the [full workspace-discovery guide](readme/workspace-discovery.md) for details.

## Repository layout

| Path              | Purpose                                                              |
| ----------------- | -------------------------------------------------------------------- |
| `skills/`         | Installable skills and their on-demand references.                   |
| `examples/`       | Fictional sample output for documentation; not installed as a skill. |
| `template/`       | Starter template for a future skill.                                 |
| `readme/`         | User guides and authoring documentation.                             |
| `AGENTS.md`       | Instructions for contributors and coding agents.                     |
| `GLOSSARY.md`     | Repository terms, including workflow and agent playbook.             |
| `CONTRIBUTING.md` | Contribution checklist and pull request guidance.                    |

## Contributing

See [local checks and automated releases](CONTRIBUTING.md#local-checks) and the [changelog](CHANGELOG.md). Development dependencies are only needed by contributors.

See [CONTRIBUTING.md](CONTRIBUTING.md) and the [skill authoring guide](readme/authoring.md). Repository documentation and skill instructions are written in English. Workspace Discovery adapts the conversation to the user's language and writes all generated documents in English.

## License

[MIT](LICENSE).
