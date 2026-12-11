# Agent Skills

Skills for AI agents, based on the open [Agent Skills](https://agentskills.io/) format.

## Available skills

| Skill | Purpose | Documentation |
| --- | --- | --- |
| [workspace-discovery](skills/workspace-discovery/SKILL.md) | Build, update, and audit workspace knowledge through a user-led interview and approved sources. | [Usage and requirements](readme/workspace-discovery.md) |

## Usage

Once the skill is available in your agent environment, ask:

> Use workspace-discovery to prepare a knowledge base for the applications I work with.

The agent starts with an interview, confirms which sources it may inspect, maps relevant applications and workflows, and proposes Markdown documents. The proposed default target is `./workspace-knowledge`. Changes are applied only after approval of the exact draft.

Choose `build` to create knowledge, `update` to maintain it, or `audit` for a report without target changes. Discovery relies on the agent's available tools; this repository does not include a scanner.

### Requirements

The default visual interaction uses an approved Lavish AXI environment. Text interaction requires user agreement. Source integrations such as GitLab, Jira, and Confluence are used only when available, relevant, and authorized.

See [Workspace Discovery](readme/workspace-discovery.md) for interaction modes, safety boundaries, discovery coverage, and expected output.

## Structure

```text
.
├── readme/
│   ├── authoring.md       # skill authoring guide
│   └── workspace-discovery.md # usage and requirements
├── skills/                # skills and supporting resources
├── template/
│   └── template-skill/
│       └── SKILL.md       # template, not an installable skill
├── AGENTS.md              # instructions for repository contributors
├── CONTRIBUTING.md        # contribution guidelines
└── LICENSE                # MIT license
```

## Adding skills

Start with the [authoring guide](readme/authoring.md) and [contribution guidelines](CONTRIBUTING.md).

## Installation

Installation instructions will be added once the repository URL and target agent environment are established. Do not install the `template/` directory.

## Language

Repository documentation and skill instructions are written in English. At runtime, skills default to English and automatically adapt user-facing output to the user's language. Explicit language preferences take precedence.

## Inspiration

- [Anthropic Skills](https://github.com/anthropics/skills)
- [Vercel Agent Skills](https://github.com/vercel-labs/agent-skills)
- [Agent Skills specification](https://agentskills.io/specification)

## License

[MIT](LICENSE).
