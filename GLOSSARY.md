# Agent Skills and Workspace Discovery

This repository defines reusable agent skills and documents how Workspace Discovery organizes evidence-backed knowledge about an engineering workspace.

## Knowledge artifacts

**Workspace knowledge base**:
A linked set of Markdown documents containing scoped, sourced information about a particular engineering workspace.

**Workflow**:
A workspace's verified sequence of actions, decisions, checks, approvals, and handoffs for a recurring task or event.

**Agent playbook**:
English, actionable instructions that tell an agent how to follow a recurring workflow within approved scope. In generated workspace knowledge, store a playbook under `workflows/` when it documents a verified workspace process; do not create a separate `playbooks/` directory by default.

_Avoid_: Using `workflow` and `playbook` as interchangeable names for empty templates. A playbook is an agent-facing, task-oriented form of a workflow.
