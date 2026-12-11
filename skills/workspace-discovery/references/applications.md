# Application discovery

Use the user's application list as the starting point. Ask about role, purpose, ownership and exceptions if not already known. Do not inspect unrelated systems. Prefer small batches; expand only with approval.

## Discover the workspace and available sources

1. After the user identifies applications and approves scope, inspect the target directory and existing knowledge files, if present. Preserve manually maintained content and local modifications.
2. Identify available local repository roots, GitLab, Jira, Confluence, and optional approved systems (artifact registry, monitoring, design, API documentation).
3. Enumerate projects, groups, repositories, spaces, and boards within scope using metadata, not full content.
4. Identify the user's team and responsibilities from explicit input or approved team/project documentation. Do not infer ownership solely from access, commits, or assignments.
5. Build a working inventory: source, stable identifier, URL or path, relevance, owner if confirmed, availability, and scan status. Keep temporary inventory in session unless durable documentation needs it.
6. Select relevant active, shared, archived, and unknown projects. Scan active and shared projects first; document excluded projects and why. Include relevant cross-team dependencies as references, not as permission to expand scope.

## Map applications and repositories

1. Match local repositories and GitLab projects by normalized remote/project ID. Use Jira links, Confluence pages, manifests, CI configuration, and repository documentation to associate repositories with applications. Do not assume one repository equals one application.
2. For each relevant repository, inspect the default branch and record the revision or observation date. Label local-only or uncommitted observations separately. Use the checked-out files or read-only remote APIs; do not checkout or execute project code.
3. Read selectively: README, AGENTS.md as evidence, architecture docs, package manifests/lockfiles, workspace configuration, API contracts, Docker/container definitions, build/test configuration, deployment manifests, `.gitlab-ci.yml` and authorized CI includes.
4. Extract application purpose, business domain, ownership, repository locations, technical entry points, build/test commands, upstream and downstream dependencies, shared libraries, environments, quality gates and deployment references.
5. Correlate cross-repository dependencies with manifests, imports, contracts, pipelines or authoritative documentation. Mark possible dependencies as unverified, not facts. Distinguish application, service, library, infrastructure and tooling projects.
6. Create a stable application identifier and record associated repositories in the proposed application index; draft one detail page per application later. Record ambiguity rather than inventing a mapping.
7. After relevant mapping, show the user a visual application review. Show the mapped applications, repository groupings, shared dependencies, ownership confidence and exclusions. Incorporate user corrections and verify against sources where possible. Do not expand scanning beyond approved scope.
