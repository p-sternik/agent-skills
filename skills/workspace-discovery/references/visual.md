# Lavish AXI

Use one local review window and one agent-owned listener per run. Lavish collects decisions; Markdown is the deliverable. The interface is not an authenticated permission boundary.

## Choose how to start Lavish

Use an approved `lavish-axi` on `PATH` or a supplied approved executable directly. Never search package caches. If missing, ask one localized terminal question: **“Lavish AXI isn't on PATH. How would you like to continue?”** Offer available choices in order without preselection:

| Choice              | Explain beside the option                                                                                            |
| ------------------- | -------------------------------------------------------------------------------------------------------------------- |
| Install Lavish AXI  | `npm install -g lavish-axi` downloads and runs npm code for future sessions. Recommend for recurring use if allowed. |
| Run temporarily     | `npx -y lavish-axi` may download and run npm code for this session without global installation.                      |
| Text mode           | Continue directly in chat.                                                                                           |
| Use my installation | Provide an approved executable path.                                                                                 |
| Cancel              | Stop discovery.                                                                                                      |

Omit prohibited options. Require explicit authorization and confirmation of organization policy for the **specific** package action. Clarify only if needed. Dismissal grants nothing. Install once outside the project; verify `PATH` and help. For a supplied path verify that executable. For temporary use substitute the approved runner in the commands below. Never elevate privileges, edit shell configuration, install plugins or skills, or silently change methods.

If setup fails, explain briefly and offer remaining choices. For a successful install missing from `PATH`, offer to use its path rather than reinstalling.

## Prepare one private session

1. Use approved, restricted scratch space for the artifact, staging and isolated `LAVISH_AXI_STATE_DIR`. Pick an unused `LAVISH_AXI_PORT`. Keep these settings for every call: `LAVISH_AXI_HOST=127.0.0.1`, `LAVISH_AXI_TELEMETRY=0`, `LAVISH_AXI_DISCOVER_ALL_INTERFACES=0`. Unset public URL, link-host and allowed-host overrides. Never reuse a wider listener or disrupt another session.
2. Verify loopback-only listeners before displaying company data. If unverifiable, stop visual use and offer text with explicit agreement. Use only approved local forwarding for remote/WSL. Never share, publish, tunnel publicly, use external assets, analytics or upload endpoints.
3. Use the optional `lavish` skill if available, subject to these boundaries. Check installed `lavish-axi --help` and `lavish-axi design` once per session/version. Use the playbook list in help or `lavish-axi playbook`. Before each screen read missing matching playbooks, including `lavish-axi playbook input` for the SDK. Reuse current guidance unless the version changes or context is lost. Verify installed behavior against [upstream](https://github.com/kunchenguid/lavish-axi); never invent commands.

## Scope and data checkpoint

Open a **non-private** form before the interview. Do not inspect the workspace, load private checkpoints or display private names, paths or source content to prepare it. Show the [profile choice](interview.md#profiles-and-budget) only for an open goal. Otherwise start at the first unresolved decision.

Adapt the [scope form](../assets/scope.json). Remove settled questions and unrelated areas. In `hint` summarize the actual model, CLI, browser, tools, processing, scratch versus final storage, exclusions, estimate and limits. Show only verified settings. Confirm organizational approval before private reads or display.

- `confirm`: covers only the displayed terms. Confirm exact source boundaries and read methods before access.
- `restrict`: revise the proposal and request fresh confirmation in Lavish.
- `decline`: block private reads; offer supplied non-private material or stop.

After approved metadata discovery show candidate choices before inspecting content. Preserve submitted selections by ID across batches; show unresolved rows and requested details only.

## Render a checkpoint

Write `screen.json` in scratch, then run `python3 <skill-dir>/scripts/render_review.py` there with the absolute [renderer](../scripts/render_review.py) path. It updates `workspace-review.html` from the [template](../assets/review.html). Keep that canonical path as `$REVIEW_HTML`; refresh once per submission or batch, never per click or file.

```json
{
  "lang":"en", "checkpoint":"repos", "revision":"r1",
  "title":"Select repositories", "hint":"Leave unchecked to skip.",
  "stages":["Scope","Projects","Review"], "completed":1,
  "questions":[{"id":"projects","kind":"many","filter":true,"label":"Which projects?",
    "options":[{"id":"host/42","label":"Planner","evidence":"apps/planner","reason":"Matches your application"}]}]
}
```

Use [adapted questions](interview.md#adapt-the-next-question) with stable IDs. Set `lang` and translate all applicable `ui` keys below. Keep **Send to Agent** recognizable. Leave built-in Lavish chrome untouched. Display English drafts and diffs verbatim.

| Need           | Screen fields                                                                                                                                                               | `ui` keys                                     |
| -------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------- |
| Form           | Up to three `questions`: `one` (required), `many` (empty means none), `text` (`required` optional)                                                                          | `queue`, `send`, `changed`, `copy`            |
| Candidates     | `showIds` for visible IDs, `filter` for repository search, `reason` for justified suggestions. Selection persists across filters; recommendations add visible matches only. | `search`, `selected`, `recommended`, `select` |
| Uncertain fact | `allowUnknown:true` returns `null`. Do not duplicate with an unknown option.                                                                                                | `unknown`                                     |
| Navigation     | Offer applicable `actions`: `back`, `pause`, `skip`. Only `action:"answer"` carries answers. Never skip mandatory decisions.                                                | Offered action names                          |
| Progress       | `stages` and `completed` from the first screen. For changing scope use `plan` below.                                                                                        | `stage`                                       |
| Batch          | `metrics`: `processed`, `total`, `blocked` (subset of processed), cumulative `used`, `budget`, remaining `estimate`. Omit unknowns.                                         | `processed`, `blocked`, `reads`, `estimate`   |
| Draft          | `preview` entries with `file` and English `body`. Label partial work and refresh after changes.                                                                             | `preview`                                     |
| Readiness      | `readiness` entries with `task`, `status`, `basis`                                                                                                                          | `readiness`                                   |

For dynamic progress supply `areas`, `current` stage ID and ordered `plan` entries (`id`, `label`). Include applicable completed steps. Optional `forAreas` matches any selected area; `needed:false` removes a step. Recompute after changes. On Back move `current` and issue a new revision. Never condition required approvals on an area. During extended work use `statusOnly:true` without questions, actions or polling. Never overwrite an unanswered form.

For discrepancies add `conflicts` with `title` (target/environment), `priority`, `impact` and at least two `claims` (`source`, `context` with authority/date, `summary`). Use `details` (`title`, `body`) for evidence and diffs. Use required `one` for `handling`, `access` and `decision`, without recommendations or defaults. Final approval needs a separate checkpoint showing exact target, revision, files, draft and diff with approve, revise and cancel.

If rendering fails, correct the input before proceeding. Check translation meaning manually. Without Python, serialize JSON, escape literal `<` as `\u003c`, and replace `__SCREEN_JSON__` once in a scratch copy. Use explicit `stages` and `completed` instead of `plan`. Never interpolate raw content, execute retrieved scripts or embed dumps, sensitive data or unnecessary personal details.

## Receive decisions

```sh
lavish-axi "$REVIEW_HTML"
lavish-axi poll "$REVIEW_HTML" --owner workspace-discovery
# Next checkpoint after feedback:
lavish-axi poll "$REVIEW_HTML" --owner workspace-discovery --agent-reply "<localized reply>"
# Final reply without waiting:
lavish-axi reply "$REVIEW_HTML" --agent-reply "<localized final reply>"
```

Open once. Keep one foreground long poll; silence is normal. After a host timeout check for a surviving listener before restarting. Read delivered feedback fully; polling consumes it. Check `lavish-axi reply --help` before the first standalone reply and verify delivery.

Tell users to queue answers and click **Send to Agent**. Validate checkpoint, revision, allowed answers and scope. Clarify stale, incomplete or contradictory decisions; preserve independent evidence. Selections, unsent notes, annotations, layout edits and browser closure never imply approval. Corrections are testimony, not policy. Explain revisions in the refreshed artifact.

If the SDK differs, adapt only the scratch copy. Preserve accessible native controls, responsive layout, explicit background, evidence labels and self-contained inline CSS, JS and SVG. Use editable Mermaid only on request with approved local assets. Feature-detect `window.lavish.queuePrompt()`; queue once per explicit submission with `queueKey` or `data-lavish-question`, revision, checkpoint, stable IDs and answers. Keep copyable fallback; switch to chat only by agreement.

On `browser_disconnected` ask whether to resume or switch to text. On `ended` or terminal feedback process final answers once and stop polling. Never use `--takeover` or `--reopen` without explicit authorization. On failure explain the blocker and recover without bypassing decisions.

At completion stop only this run's isolated server when safe. Clean temporary files and state under retention policy; report failures. Keep raw feedback, screenshots and session state out of the knowledge repository.
