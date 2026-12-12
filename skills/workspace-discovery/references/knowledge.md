# Stage workspace knowledge

Use approved private scratch space; audit produces findings only. Create a page only for useful verified knowledge or a consequential gap. Preserve workspace conventions. Use relative Markdown links, stable English filenames and actual IDs. No configuration file or empty scaffolding.

## Put each fact in one place

- `AGENTS.md`: English entry point. Route by intent and target. Include source precedence, governing policy, repository instructions, access limits and current verification. For playbooks include the [shared routing and outcome rules](workflows.md#routing-and-outcomes) once.
- `applications/index.md`: ID, purpose, owner and detail link. In `applications/<app-id>.md` map component → repository/path → stack → implementation and tests → delivery by environment. Include architecture, dependencies, authoritative sources, constraints and relevant variants. Link shared repository mappings rather than copying IDs.
- `workflows/`: use the [playbook rules](workflows.md) for confirmed procedures.
- `context.md`: shared domain terms, organization, systems and collaboration boundaries. `responsibilities.md`: individual versus team duties, handoffs, approval authority and escalation.
- Keep source links and limits beside the task or app. Extract `systems/<system-id>.md` only for verified navigation, queries or constraints shared across apps. Separate access boundaries. Keep tool inventories and grants out of durable knowledge.
- `standards/<topic>.md`: mandatory policy versus recommendations, enforcement, exceptions, owner and conflicts.

## Evidence and updates

For incremental updates retain relevant stable source IDs, revisions or scoped file fingerprints alongside their claims. When a dependency view is selected, include a compact diagram of verified component relationships on the relevant page. Label the direction and evidence for each edge. Use a text edge list if diagrams are unsupported; separate unverified links. Prefer inline SVG for the visual review.

State scope, sources and actual last verification date; label partial checks. Place selected canonical repository, tracker, documentation and delivery links beside the relevant mapping or task. Cite risky claims inline with credential-free links or paths and revisions. Distinguish verified facts from testimony (role, date, scope; no transcript or unnecessary personal data).

Update only changed sections. Preserve manual facts and stronger evidence. Flag stale or inaccessible sources, conflicts and proposed removals for review. Unchanged evidence needs no rewrite; refresh dates only after verification.
