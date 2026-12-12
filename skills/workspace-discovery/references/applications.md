# Application discovery

Start with a named application, approved directory or project group. Discover candidates even if the user does not know the application names. Prefer small batches; expand only with approval.

## Local scanner

For approved local metadata discovery, prefer the bundled [scanner](../scripts/scan.py) with Python 3. Run from outside the inspected project with an absolute skill path. Use only a confirmed canonical root and approved positive remaining limits; pass exact root-relative exclusions with repeated `--exclude`. Example:

```sh
python3 -I /path/to/skill/scripts/scan.py /approved/root --depth 4 --budget 80 --limit 20 --exclude archived
```

Default mode lists checkout roots, stops at each checkout and reads only bounded `.git/config` for origin identity. A `.git` file is a marker, never a pointer to follow. `remote: null` means unknown. `same_remote_as` groups duplicate clones; retain distinct paths and local changes. Never construct a web URL from this hint. If origin reads are not approved, exclusions cannot be expressed, or Python is unavailable, use narrower approved metadata reads instead. For further batches narrow the root or exclude completed subtrees.

Only for a selected repository with approved manifest reads, run the same command with its root, rebased exclusions and `--selected`. The limit now counts manifest signals. Group by component path to identify possible monorepos. Compare path and SHA-256 pairs with prior observations; verify active build targets before asserting a stack or monorepo. Both modes skip symlinks and common dependency/build directories. Report `limited`, `gaps`, depth boundaries, skipped paths and unsupported signals as coverage limits. Never treat missing output as proof of absence.

## Discover the workspace and available sources

1. Reuse approved existing mappings and explicit repository selections. Distinguish permission to list candidates from selection for content inspection.
2. Within approved roots, locate checkout markers (`.git` files or directories) and obtain sanitized remote identities when available. Respect exclusions and depth limits; do not follow symlinks outside scope. In approved namespaces list project metadata, including archived status and canonical web links. Stop at the approved batch limit.
3. Group candidates by instance and stable project ID or normalized remote path. Strip credentials and query strings. Keep distinct hosts, forks and mirrors separate until their relationship is verified.
4. Identify the user's team and responsibilities from explicit input or approved team/project documentation. Do not infer ownership solely from access, commits, or assignments.
5. Build a working inventory: source, stable identifier, URL or path, relevance, owner if confirmed, availability, and scan status. Keep temporary inventory in session unless durable documentation needs it.
6. Show candidates by app with path or safe web link, status and match evidence. Recommend active or shared projects tied to the task. Offer individual selection, accept recommended set, add a missing path/link, request another batch or skip all. If none match, offer a narrower anchor or supplied material. Keep excluded projects and reasons in session for coverage reporting.
7. Inspect content only for explicitly selected, authorized projects. Leave new headless candidates pending. Treat cross-team dependencies as references unless separately selected and approved.

For links alone, stop at selected metadata and pass the links to staging. For application or delivery mapping, use only the relevant checks below.

## Map applications and repositories

1. Correlate repository identities with tracker links, documentation, manifests and build targets. Map each app to one or more repository paths. A monorepo may serve several apps; keep component paths distinct.
2. For each relevant repository, inspect the default branch and record the revision or observation date. Label local-only or uncommitted observations separately. Use the checked-out files or read-only remote APIs; do not checkout or execute project code.
3. Detect the stack per component from the nearest manifests, lockfiles, runtime pins and build definitions. Check repository instructions, tests and scoped CI targets for implementation conventions and supported checks. A file name suggests a candidate; verify the active path before documenting a command. Keep conflicting signals open.
4. For delivery, trace CI entry points, approved includes, deployment manifests and artifact references. Propose component → pipeline/job → artifact → environment mappings with evidence links. Let the user select targets and choose mapping only or a deployment playbook. Verify the selected paths; an inaccessible external pipeline is a gap, not evidence of direct deployment.
5. Correlate cross-repository dependencies with manifests, imports, contracts, pipelines or authoritative documentation. Mark possible dependencies as unverified, not facts. Distinguish application, service, library, infrastructure and tooling projects.
6. Assign a stable application ID. Link the index to the detail page containing repository mappings, component paths, purpose, ownership, entry points and relevant workflow variants.
7. In the existing Lavish review, group matching components. Show app, path, inferred stack, source roles, delivery target, evidence and gaps. Mark suggestions as detected, confirmed by the user or verified against a source. Offer split, regroup, correct or skip. Ask only about consequential differences; recheck corrections within scope. In text summarize the same choices; headless records pending questions.
