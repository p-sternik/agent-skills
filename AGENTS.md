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
- Skills must default to English at runtime, automatically adapt user-facing output to the user's language, and honor explicit language preferences. Preserve technical identifiers and filenames.
- Do not store secrets or private data.
- Do not claim tests or validation were performed unless they actually ran.

No automated tests, validation pipeline, or publication process is configured yet.
