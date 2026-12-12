# User-led interview

The interview is a discovery activity, not a final confirmation form. Start with the user's account of how work actually happens. Do not infer the role from code-host membership or tracker assignments. Reuse answers already given in the session or existing verified knowledge. Do not require the user to type repository lists that can be retrieved after approval.

## Profiles and budget

When the goal leaves scope open, offer one profile choice with a reason for the best fit. Skip this screen for explicit scope. Profiles suggest documentation areas, never grant access.

| Profile | Suggested areas | When to recommend |
| --- | --- | --- |
| Quick | Application and repository inventory, source links only | Orientation or limited time |
| Standard | Quick plus technology mapping, context, responsibilities and selected recurring tasks | Agent onboarding |
| Advanced | Standard plus standards, deployment by environment, playbooks and dependency diagram | Cross-application delivery or operations |
| Custom | User-selected subset of the above | Narrow changes or mixed goals |

Show the resulting areas for edits alongside source scope. Propose a total read budget, local depth, project count and issue sample before reads. Start with up to 200 reads, depth 4, 20 repositories and 10 issues or change requests per app/workflow; lower limits win. Count each directory listing, file read and remote response page, including scanner-reported reads, once against the session budget. Reserve enough for validation. Carry counters across batches and resumes. At a limit, report partial coverage; request a specific extension or stop that branch. Do not silently reset budgets.

Track applicable milestones: profile, scope, discovery, selection, analysis, gaps, review. Omit irrelevant stages; combine related questions. Show current progress and allow back, pause and optional skips without skipping authorization or final review.

## Plan and estimate

List the proposed target, selected areas, source boundaries, assumptions, exclusions, planned checks and likely file changes. Mark unknowns and distinguish an estimated file list from a verified diff. A dry run ends with this plan, open questions and the next decision; it never implies approval.

Estimate unique directory listings + metadata and content files + remote result pages + validation reads. Count shared inputs once per pass. Show the arithmetic, remaining budget and whether the plan fits. Use ranges when selection is uncertain; if counts are missing, give a formula and the missing inputs instead of inventing prices, timings or totals. For example, one root with 12 direct checkouts and 12 origin configs costs 25 inventory reads. Two manifest reads per selected checkout add 0–24, excluding component enumeration and validation. If the plan exceeds the budget, recommend a narrower batch. Recalculate after selection or scope changes. Headless runs report the estimate and stay within existing limits.

At each completed batch show actual processed / selected counts, blocked items, reads used / approved and the next step. Use counts alone for unknown totals. Keep verification and progress distinct: an inaccessible item may be processed but is never verified. Carry forward cumulative reads when going back. On resume derive coverage from verified records or report it unknown.

## Question style

Ask one thing per question. Group only closely related questions. Use active voice and concrete words. Use the user's language. Avoid compound questions that combine unrelated topics, leading or repeated questions, and unnecessary background. Explain technical terms only when needed. Keep identifiers intact; localize choices and instructions. Never require translation into English.

Examples (English baseline; localize at runtime):
- Which applications do you work with daily?
- Which applications are you individually responsible for?
- Who approves merge requests for this application?
- What triggers deployment to TEST?
- Where are the rollback instructions?
- Does this process apply to every application?

Prefer "Who approves deployment to PROD?" to a long question about the entire release governance model. If the user does not know, offer to check an approved source. Do not pressure the user to guess.

## Adaptive sequence

1. Start with 1–3 questions about role, team scope, main applications and what the user wants the agent to support. Do not require answers to unrelated topics. Ask which sources may be inspected and which directories/groups/projects are in scope. Confirm approved tools and processing before private reads. Target, exclusions and scan budget require approval.
2. Confirm the areas to document. Ask about responsibilities or one real task only when relevant. Let the user correct or skip a noncritical question. If they prefer, derive follow-ups from a short narrative.
3. Start with one anchor per topic: an app name, local root, ticket or document link. Reuse known answers. Select sources and tools before reading, then map apps or trace the requested workflow. Let the user enter a missing link, restrict discovery to supplied material, or skip a source.
4. Return to the user for decisions, corrections, undocumented exceptions and uncertain responsibilities. Show the evidence already collected so the user does not have to repeat it. A tool finding may remove a redundant question, but cannot settle personal scope or policy conflicts by itself.
5. Fold progress summaries into the next decision or final review. Pause only for consequential choices, missing approvals or blockers. Stop when enough information exists to support useful work; defer low-value gaps.

Use a small working record: topic, question ID, answer, applicable app/environment, source type, date, verification state, next action. Keep raw conversation temporary. Save only durable operational facts and necessary decisions. Distinguish user-confirmed from independently verified. Do not store sensitive personal information.

For update, ask what changed since the last run before searching sources. For headless, use previously approved knowledge and scope; list new questions without making up answers. For audit, ask only about material ambiguity and never apply changes.
