# Repository instructions

This repository stores skills in the Agent Skills format.

- Place installable skills only in `skills/<name>/SKILL.md`.
- `template/` contains a template, not an installable skill.
- Do not add skills or tools outside the user's requested scope.
- When creating a skill, follow `readme/authoring.md` and the current Agent Skills specification.
- Each skill must clearly state its purpose, activation conditions, and completion criteria.
- Add directories and dependencies only when needed.
- Update the skill catalog in `README.md` when adding or removing a skill.
- Write repository documentation, skill instructions, and templates in English. Use lowercase, hyphen-separated skill directory names.
- Skills must default to English at runtime and adapt user-facing interaction to the user's language. Generated agent instructions and playbooks remain in English regardless of the user's language; descriptive knowledge may follow the skill's language policy. Preserve technical identifiers and filenames.
- Use the repository terms in `GLOSSARY.md`. Store workspace-discovery playbooks under `workflows/` rather than adding a parallel `playbooks/` directory by default.
- For any agent-facing document, follow [Writing for agents](readme/authoring.md#writing-for-agents).
- Do not store secrets or private data.
- Do not claim tests or validation were performed unless they actually ran.

Use `make check` for repository checks and `make test-e2e` for onboarding changes. Follow [release and commit rules](CONTRIBUTING.md#releases). Keep version metadata synchronized with `VERSION`.
