# Validation and review

Use localized visual summary with changed files, diff, evidence, unresolved questions and explicit approval of exact draft revision. Do not block on optional unknowns, but never present unsafe procedures as ready to execute. In headless return proposal and questions; audit is report-only.

## Validate the generated knowledge

For a complete, approved Markdown tree, run `python3 -I /path/to/skill/scripts/validate_knowledge.py /approved/tree --budget 50` with the actual remaining read allowance. The [local validator](../scripts/validate_knowledge.py) checks inline Markdown links and simple heading anchors, application index rows and shared playbook outcomes. Count reported reads. Exit 1 means findings, 2 means incomplete validation. Fix or disclose findings before review. If the draft contains only a partial diff, the tree includes unrelated files, access is limited or Python is unavailable, check only the authorized pages and their links manually. Never expand scope for validation.

- Check that application IDs are unique, mappings are consistent, and internal links resolve.
- Compare the draft with selected areas, projects, links, environments and tasks. Account for each selection or report a gap. Exclude skipped items from new content. Check external links against approved evidence without probing unapproved destinations.
- Check that all newly authored document text is English, including descriptive headings and gap notes. Preserve identifiers and quotations.
- Check that each task resolves to the intended component, repository path, source instance and environment. Verify variant links and whether they replace or supplement shared steps.
- Check that critical steps, approvals, owners, dependencies, and commands have evidence or explicit unknown markers.
- Check that task routing has an explicit priority and distinguishes implementation, review, triage, release, and deployment intent.
- Check that every workflow gate has an explicit failure branch, that dependent steps stop after a failed or blocked gate, and that final reports use the status contract in `AGENTS.md` with the defined distinctions between its four outcomes.
- Check that each repository/application identifier has one canonical home; other pages link to it instead of copying it.
- Check that incomplete operational procedures are marked readiness-only and identify the verified gate that blocks execution.
- Check for contradictions, duplicate facts, stale metadata, unsupported assumptions, and accidentally included sensitive information.
- Verify that `AGENTS.md` is concise and usable as a navigation entry point. Do not load all documents into an ordinary task context.
- Walk through relevant tasks read-only. Where variants exist, trace the same intent for two targets, then omit the target: expect distinct guidance and a clarification, respectively. Simulate a missing connector and a denied read; verify scoped fallback only for the former. Report gaps without executing the workflows.
- If validation fails, correct safe staged documentation changes or report unresolved issues. Do not claim complete coverage if sources were unavailable or results were truncated.

## Final review and apply

Present staged changes and validation results in the visual review (or explicit text fallback). For every requested revision, update the draft, rerun affected checks and request renewed approval of the resulting revision. Capture the target baseline and draft revision (e.g. hashes of relevant files and proposed content); if either changes after review, invalidate the approval and show the new diff. Apply only the explicitly approved revision and file set, preserving manual content and unrelated modifications. No deletion without specific approval. Check paths remain inside the target and do not follow escaping symlinks. Recheck links and safety after applying. If cancelled, ended without approval, or headless, leave the target unchanged. Audit is always report-only. No commit, push or remote mutation.

## Report results and handoff

Summarize readiness by requested task and target in the review and final report. Use **Documented** when the guidance and required checks are verified, **Assessment only** when useful checks exist but execution gates are unresolved, and **Blocked** when essential evidence is missing. Cite the evidence or name the missing prerequisite and next action. These describe documentation readiness, not execution results or permission. Never turn scan percentages into readiness claims.

Return a concise report with:

- Mode, approved scope, target path, and sources inspected.
- Counts of applications, repositories, tracker projects, documentation scopes and workflows discovered, scanned, skipped, or inaccessible (where applicable).
- Files created or updated, or proposed changes in audit mode.
- Verified operational findings and important application-specific differences.
- Unresolved questions, conflicting evidence and coverage limitations, in [gap priority order](decisions.md#resolve-evidence-and-knowledge-gaps).
- Validation results and recommended next actions, ordered by operational impact.

Summarize coverage per selected area: verified / selected, partial, blocked and skipped, with budget consumed and remaining. Distinguish an unknown denominator from zero. For updates show the previous → proposed scope and evidence changes. Offer an optional English Markdown export of the sanitized summary as `discovery-report.md`. Include it in the reviewed file set only on request in interactive build/update. Audit and headless return report text only; never export automatically.

Show the final local diff when available and distinguish staged, approved/applied, cancelled and audit-only results. Report which stages and decisions were completed, skipped or blocked and whether scratch cleanup succeeded. Ask the user to review before committing, pushing, or promoting this knowledge as an approved policy. Do not perform those actions automatically.
