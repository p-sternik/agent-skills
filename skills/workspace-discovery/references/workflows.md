# Workflow discovery

Do not walk through every workflow by default. Ask the user about a real example: trigger, next action, responsible actor, checks and handoff. Use targeted follow-up questions for different applications and environments. Never infer authorization from a historical action.

## Discover workflows and responsibilities

For the one relevant workflow selected by the interview (feature development, bugfix, code review, release, deployment, or incident response):

1. Ask the user to describe the actual steps, actors and exceptions first. Then find canonical instructions. Corroborate them using relevant Jira transitions, merge requests, CI configuration, pipeline metadata, and runbooks when accessible.
2. Identify triggers, required inputs, prerequisites, actors, tools, sequence, decision points, quality gates, expected outputs, verification, approvals, stop conditions, and escalation.
3. Identify differences by application, environment, team, or release type. Document shared steps once and link application-specific overrides. Do not merge incompatible processes into one generic procedure.
4. For deployment, distinguish build, artifact publication, release, deployment and promotion. Identify actual pipeline/job names, triggers, dependencies, environment protections, approval requirements, verification and rollback references when confirmed. Never test a deployment by running it.
5. For incidents, document authorized diagnostic sources, severity/escalation rules, ownership, and recovery references. Do not infer emergency permissions.
6. Record the user's confirmed responsibilities, recurring activities, handoffs, and decision authority. Distinguish personal duties from team-wide responsibilities.
