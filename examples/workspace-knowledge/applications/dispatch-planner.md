# Dispatch Planner

> **Fictional example.** See [the example notice](../README.md). This page is not documentation for a real application.

## Scope

The Dispatch Planner is a fictional internal application for preparing daily parcel-delivery plans.

## Ownership and canonical repositories

- Team: Operations Platform (fictional).
- API repository: `FABLE/dispatch-api` (simulated project ID).
- Web repository: `FABLE/dispatch-web` (simulated project ID).
- Individual service ownership beyond the team is unknown in this example.

## Architecture and dependencies

The simulated repository overview describes a web client and an API. It mentions a route-optimization capability but does not identify its owner or interface. Treat that relationship as **unverified**.

## Choose the component

| Target           | Implementation and verification                                                                                                                                |
| ---------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| API (Java)       | Keep planning rules in the domain layer. Verify through the API contract and check the [merge requirement](../standards/testing.md).                           |
| Web (TypeScript) | Keep presentation changes in the client. Check the planner view against the API response and consult the [smoke-test recommendation](../standards/testing.md). |

Use the shared task routes in [AGENTS.md](../AGENTS.md).

## Sources and delivery

| Need                | Source and scope                                                                                                                                     |
| ------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| Code and CI         | The GitLab projects listed above. Instance and access method are unknown; use only approved project metadata and relevant CI configuration.          |
| Acceptance criteria | The Jira issue linked to the requested work. Project key and access method are unknown; do not search unrelated projects.                            |
| Business rules      | The designated Confluence planning page. Page ID and access method are unknown; request or follow only an approved scoped link.                      |
| Deployment          | Simulated CI builds separate artifacts. Environment names, deployment jobs, approvals and rollback are unknown; no deployment procedure is verified. |

## Relevant guidance

- [Feature development workflow](../workflows/feature-development.md)
- [Testing standard](../standards/testing.md)

## Sources

- `EX-REPO-01` — simulated README and repository map; not inspected from a real repository.
- `EX-INT-01` — synthetic interview scenario.

## Last verified

Not applicable. This fictional application was not verified against live sources.
