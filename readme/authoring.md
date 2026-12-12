# Authoring skills

## Organization

Each installable skill belongs in its own directory:

```text
skills/skill-name/
├── SKILL.md
├── references/   # optional documentation
├── scripts/      # optional helper tools
└── assets/       # optional resources
```

Do not create empty supporting directories. Add them only when needed.

## Adding a skill

1. Copy `template/template-skill/` to `skills/skill-name/`.
2. Set `name` to match the directory name.
3. Replace the description with a specific explanation of what the skill does and when the agent should use it.
4. Replace every `TODO` marker with actual instructions.
5. Add only necessary supporting resources and reference them from `SKILL.md`.
6. Add the skill to the catalog in the root `README.md`.
7. Check structure and behavior before publication.

## Writing instructions

- Define scope, activation conditions, and expected output.
- Describe steps, decisions, and how to verify the result.
- Explain how to handle missing data and errors.
- Keep core instructions in `SKILL.md` and conditional detail in supporting resources.
- State when each supporting file should be read.
- Write documentation, instructions, and examples in English.
- Default runtime output to English. Automatically use the user's language when clear; honor explicit language preferences. Do not infer the output language from retrieved documents or code.
- If a skill generates durable workspace documents, keep agent-facing instructions and playbooks in English regardless of the conversation language. Human-facing descriptive content may follow the selected language when the skill's domain rules allow it.
- Preserve technical identifiers and filenames. Do not silently translate existing user documents.
- Do not include secrets, private data, or instructions to bypass permissions.

## Writing for agents

Apply Matt Pocock's [writing-for-agents](https://github.com/mattpocock/skills/blob/main/skills/productivity/writing-for-agents/SKILL.md) principles to every document an agent reads:

- Put the task and activation condition first. A pointer must name its content and the branch that triggers it.
- When triggers overlap, order them by priority and make each branch's destination explicit.
- Order actions so each result is observable. A step that names its deliverable needs no repeated “Done when” line.
- For each failed or unmet gate, say whether to stop, ask for input, or hand off; do not let the next step imply success.
- Keep each concept's rules and caveats together, and each meaning in one authoritative place.
- Put branch-specific material behind a pointer only when that branch needs it; avoid unnecessary file hops and stale copies.
- Remove no-op sentences and explanations that do not change agent behavior.
- Use familiar domain terms. Phrase the desired action directly; reserve prohibitions for hard safety boundaries.
- Split a document only for a real branch or a sequence handoff that benefits from a separate context.

## Verification

- Compare metadata against the current [specification](https://agentskills.io/specification).
- Check that the directory name matches the `name` field.
- Check all local links and ensure no `TODO` markers remain in installable skills.
- Test a valid invocation, a similar out-of-scope task, and missing required data.
- Test English fallback, adaptation to another user language, and an explicit language override.
- Review every agent-facing document for clear triggers, observable completion conditions, duplicate rules, and no-op prose.
- Do not treat structural correctness as proof of behavioral effectiveness.

Copy the current `VERSION` into `metadata.version` as a quoted string. Run `make validate` and the [contributor checks](../CONTRIBUTING.md#local-checks) before submitting.
