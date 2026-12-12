# User-led interview

## Profiles and budget

**Known goal:** go straight to missing scope decisions. For repository links only, confirm the root and handling, let the user select candidates, then review the links. Skip role, stack and deployment questions.

**Open goal:** offer the `profile` choice from the [question bank](../assets/questions.json) in Lavish or a numbered text list. Explain coverage in each option. Suggest Quick for orientation, Standard for daily onboarding, Advanced for delivery and dependencies, or Custom for mixed needs. Put the best fit first with a concrete reason. Leave choices unselected.

Let the user include, defer or skip areas. Confirm the [estimated reads](#plan-and-estimate), target, source boundaries, exclusions and tools before inspection. Start with one anchor per topic: an app, folder, issue or page. Accept supplied material alone. Do not ask for a list the agent can retrieve after approval.

Propose up to **200 reads**, depth **4**, **20 repositories** and **10 issues or change requests per app/workflow**. Lower limits win. Reserve validation reads. Carry spent reads across batches, Back and resume. At a limit report partial coverage; request a specific extension or stop that branch.

## Plan and estimate

Show target, areas, sources, exclusions, checks, likely file changes and assumptions. Distinguish an estimate from a verified diff. For dry runs finish with open questions and the next decision.

Count unique directory listings + files + remote response pages + validation reads. Count shared inputs once per pass; include scanner-reported reads once. Example: one root, 12 direct checkouts and 12 origin configs require 25 inventory reads. Show a range or formula when inputs are unknown. Compare with remaining budget, suggest a smaller batch if necessary and recalculate after scope changes. Headless runs report estimates within existing limits.

At batch boundaries show processed / selected, blocked, reads used / approved and next step. Do not count inaccessible items as verified. Report unknown totals or resumed coverage as unknown. Combine progress with the next decision or review.

## Adapt the next question

1. Check prior answers, current verified knowledge and the narrowest approved automatic check, in that order. Ask only if uncertainty affects access, an important claim or the deliverable. Never infer a user's responsibilities from membership or assignments. Audit asks only about material ambiguity.
2. Adapt one [question pattern](../assets/questions.json) or create a focused question with a stable ID. Group only decisions at the same approval boundary. Populate choices from evidence. If none exist, request one useful anchor or offer to skip. Show the evidence behind any recommendation; omit it when options are tied. Never steer policy decisions.
3. Translate the finished screen yourself, including help, recommendations, stage names, controls and accessible labels. Reuse translations until the language changes. Ask one concrete thing per question. Match the user's terminology: explain with an example for guided help, or show exact paths and versions for technical users. Adapt on request without an experience survey.
4. Allow corrections, optional skips and “I don't know” for facts. Check approved evidence once, offer a scoped lookup if needed, then record any remaining gap and its effect. Never repeat the question or mistake uncertainty for permission. Required approvals must include a way to decline.
5. After a change, recompute relevant stages, recommendations and cost. Drop irrelevant steps, reopen affected decisions and invalidate obsolete drafts. Preserve unrelated answers. Explain what changed. Stop interviewing when the selected work can proceed.

Track only relevant decisions, scope, source, date and verification status. Keep raw conversation temporary. Save durable operational facts and necessary decisions only; distinguish testimony from independently verified evidence.
