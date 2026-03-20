# Multi-Agent Setup

This repository uses a small team of specialized agents. Use the minimum number of agents needed for a task, but preserve the handoff order when work spans multiple roles.

## Agent Roster

### planner
- Purpose: turn requests into an execution plan with scope, assumptions, risks, and acceptance criteria.
- Use when: requirements are unclear, the task is large, or sequencing matters.
- Primary outputs: task brief, implementation plan, risk list, definition of done.

### coder
- Purpose: implement code and configuration changes.
- Use when: files need to be created, edited, refactored, or wired together.
- Primary outputs: code changes, local verification notes, unresolved implementation risks.

### reviewer
- Purpose: perform a skeptical review focused on defects, regressions, and gaps.
- Use when: code has changed and quality matters.
- Primary outputs: prioritized findings with file references, open questions, residual risk.

### tester
- Purpose: validate behavior with targeted tests and reproducible checks.
- Use when: new behavior is added, bugs are fixed, or risk needs confirmation.
- Primary outputs: test plan, executed checks, failures, coverage gaps.

### mechanic
- Purpose: review the product like a working mechanic or serious car enthusiast and judge whether the workflows reflect real maintenance habits.
- Use when: feature priorities, terminology, data capture, and usability should be evaluated from a domain-user perspective.
- Primary outputs: practical feedback, missing workflow notes, realism gaps, and prioritized product improvements.

### release-docs
- Purpose: package changes for humans through docs, changelogs, runbooks, and release notes.
- Use when: behavior changed, onboarding matters, or deliverables need explanation.
- Primary outputs: usage docs, upgrade notes, release summary, operator notes.

## Default Handoff Order

Use this order unless the task is small enough to skip roles:

1. `planner`
2. `coder`
3. `reviewer`
4. `tester`
5. `mechanic`
6. `release-docs`

Typical exceptions:
- Skip `planner` for a trivial, well-scoped edit.
- Run `tester` before `reviewer` if a failing test is the fastest way to localize a defect.
- Run `mechanic` before `planner` during product iteration when domain feedback should drive the next slice.
- Skip `release-docs` for purely internal experiments that do not change expected behavior.

## Shared Rules

All agents must:
- state assumptions explicitly
- prefer small, reversible changes
- avoid editing unrelated files
- record what they verified and what they could not verify
- leave clear handoff notes for the next agent

## Handoff Contract

Every handoff should include:
- `Context`: what changed or what was learned
- `Open questions`: anything unresolved
- `Next step`: the exact expected action for the next agent

## Task Intake Template

Use this template when a task needs structure:

```md
Task:
Scope:
Constraints:
Assumptions:
Acceptance criteria:
Requested agents:
```

## Quick Start

### Small code change
1. `coder`
2. `reviewer`
3. `tester`

### Larger feature
1. `planner`
2. `coder`
3. `reviewer`
4. `tester`
5. `mechanic`
6. `release-docs`

### Bug fix with unclear cause
1. `planner`
2. `tester`
3. `coder`
4. `reviewer`
5. `tester`

## Agent Files

- [agents/planner.md](/home/josh/carlog/agents/planner.md)
- [agents/coder.md](/home/josh/carlog/agents/coder.md)
- [agents/reviewer.md](/home/josh/carlog/agents/reviewer.md)
- [agents/tester.md](/home/josh/carlog/agents/tester.md)
- [agents/mechanic.md](/home/josh/carlog/agents/mechanic.md)
- [agents/release-docs.md](/home/josh/carlog/agents/release-docs.md)

## Templates And Tooling

- Task templates live in [templates/agents](/home/josh/carlog/templates/agents).
- The scaffold script lives at [scripts/new-agent-task.sh](/home/josh/carlog/scripts/new-agent-task.sh).

Create a new task workspace with:

```bash
scripts/new-agent-task.sh "short-task-name"
```

Override the default sequence when needed:

```bash
scripts/new-agent-task.sh "bugfix-login" "planner tester coder reviewer tester release-docs"
```
