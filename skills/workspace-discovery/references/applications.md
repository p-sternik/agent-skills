# Application discovery

Use the user's application list as the starting point. Ask about role, purpose, ownership and exceptions if not already known. Do not inspect unrelated systems. Prefer small batches; expand only with approval.

## Discover the workspace and available sources

1. After the user identifies applications and approves scope, inspect the target directory and existing knowledge files, if present. Preserve manually maintained content and local modifications.
2. Use the approved read paths selected for this topic. Within approved roots or namespaces, inspect only metadata needed to locate candidate repositories and components.
3. Group candidates by instance and stable project ID or normalized remote path. Strip credentials and query strings. Keep distinct hosts, forks and mirrors separate until their relationship is verified.
4. Identify the user's team and responsibilities from explicit input or approved team/project documentation. Do not infer ownership solely from access, commits, or assignments.
5. Build a working inventory: source, stable identifier, URL or path, relevance, owner if confirmed, availability, and scan status. Keep temporary inventory in session unless durable documentation needs it.
6. Select relevant active, shared, archived, and unknown projects. Scan active and shared projects first; document excluded projects and why. Include relevant cross-team dependencies as references, not as permission to expand scope.

## Map applications and repositories

1. Correlate repository identities with tracker links, documentation, manifests and build targets. Map each app to one or more repository paths. A monorepo may serve several apps; keep component paths distinct.
2. For each relevant repository, inspect the default branch and record the revision or observation date. Label local-only or uncommitted observations separately. Use the checked-out files or read-only remote APIs; do not checkout or execute project code.
3. Detect the stack per component from the nearest manifests, lockfiles, runtime pins and build definitions. Check repository instructions, tests and scoped CI targets for implementation conventions and supported checks. A file name suggests a candidate; verify the active path before documenting a command. Keep conflicting signals open.
4. Trace delivery separately: CI entry points, approved includes, deployment manifests, artifacts and environment targets. Record the evidence for each component's build, checks, release and deployment path. An inaccessible external pipeline is a gap, not evidence that the repository deploys directly.
5. Correlate cross-repository dependencies with manifests, imports, contracts, pipelines or authoritative documentation. Mark possible dependencies as unverified, not facts. Distinguish application, service, library, infrastructure and tooling projects.
6. Assign a stable application ID. Link the index to the detail page containing repository mappings, component paths, purpose, ownership, entry points and relevant workflow variants.
7. In the existing Lavish review, group matching components. Show app, path, inferred stack, source roles, delivery target, evidence and gaps. Mark suggestions as detected, confirmed by the user or verified against a source. Offer split, regroup, correct or skip. Ask only about consequential differences; recheck corrections within scope. In text summarize the same choices; headless records pending questions.
