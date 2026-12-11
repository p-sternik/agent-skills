# Validation and review

Use localized visual summary with changed files, diff, evidence, unresolved questions and explicit approval of exact draft revision. Do not block on optional unknowns, but never present unsafe procedures as ready to execute. In headless return proposal and questions; audit is report-only.

## Validate the generated knowledge

- Check that application IDs are unique, mappings are consistent, and internal links resolve.
- Check that discovered relevant applications have entries or explicit coverage gaps.
- Check that workflow variants are linked to the correct applications and environments.
- Check that critical steps, approvals, owners, dependencies, and commands have evidence or explicit unknown markers.
- Check for contradictions, duplicate facts, stale metadata, unsupported assumptions, and accidentally included sensitive information.
- Verify that `AGENTS.md` is concise and usable as a navigation entry point. Do not load all documents into an ordinary task context.
- Run a read-only knowledge walkthrough: select a representative Jira issue or a hypothetical task, identify the application and authoritative sources, locate applicable workflows and checks, and report missing context. Never implement, deploy, publish or modify a remote system during the walkthrough.
- If validation fails, correct safe staged documentation changes or report unresolved issues. Do not claim complete coverage if sources were unavailable or results were truncated.

## Final review and apply

Present staged changes and validation results in the visual review (or explicit text fallback). For every requested revision, update the draft, rerun affected checks and request renewed approval of the resulting revision. Capture the target baseline and draft revision (e.g. hashes of relevant files and proposed content); if either changes after review, invalidate the approval and show the new diff. Apply only the explicitly approved revision and file set, preserving manual content and unrelated modifications. No deletion without specific approval. Check paths remain inside the target and do not follow escaping symlinks. Recheck links and safety after applying. If cancelled, ended without approval, or headless, leave the target unchanged. Audit is always report-only. No commit, push or remote mutation.

## Report results and handoff

Return a concise report with:

- Mode, approved scope, target path, and sources inspected.
- Counts of applications, repositories, Jira projects, Confluence spaces and workflows discovered, scanned, skipped, or inaccessible (where applicable).
- Files created or updated, or proposed changes in audit mode.
- Verified operational findings and important application-specific differences.
- Unresolved questions, conflicting evidence, and coverage limitations.
- Validation results and recommended next actions, ordered by operational impact.

Show the final local diff when available and distinguish staged, approved/applied, cancelled and audit-only results. Report which stages and decisions were completed, skipped or blocked and whether scratch cleanup succeeded. Ask the user to review before committing, pushing, or promoting this knowledge as an approved policy. Do not perform those actions automatically.
