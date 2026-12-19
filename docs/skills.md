# Skill reference

[Back to ai-sdlc](../README.md#reference)

[setup-ai-sdlc](../skills/core/setup-ai-sdlc/SKILL.md) pins 21 skills from [mattpocock/skills](https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336).
We checked the workflow on 2026-10-10 against version 1.3.1 plus the changes queued after that release.

In Claude Code, you can run all 21 with `/name`. The agent can also invoke 10 of them.

## Manual only

These skills set `disable-model-invocation: true`. Start each step yourself.

| Skill | Purpose |
| --- | --- |
| `setup-matt-pocock-skills` | Configure the issue tracker and domain docs. |
| `grill-with-docs` | Interview you and record decisions as you go. |
| `to-spec` | Turn the conversation or map into a spec. |
| `to-tickets` | Split the spec into tickets and identify dependencies. |
| `implement` | Build and commit one piece of work. |
| `implement-spec` | Coordinate subagents across the plan and review the integration branch. |
| `wayfinder` | Map open questions across sessions. |
| `improve-codebase-architecture` | Find hard-to-change modules and discuss redesigns. |
| `retro` | Propose checks or rules after a difficult session. |
| `handoff` | Save context for the next session. |
| `wait-what` | Explain the last answer in simpler terms. |

## Available to you and the agent

The agent can select a skill from its description. A dash means there is no direct caller in this flow.

| Skill | Purpose | Used by |
| --- | --- | --- |
| `grilling` | Work through design questions. | `grill-with-docs`, `wayfinder`, `improve-codebase-architecture` |
| `domain-modeling` | Maintain the glossary and ADRs. | `grill-with-docs`, `wayfinder`, `improve-codebase-architecture`, `ship` (ADR format) |
| `tdd` | Write a failing test before the code. | `implement` where possible, `implement-spec` subagents |
| `codebase-design` | Design module interfaces and boundaries. | `tdd` when the interface is open, `improve-codebase-architecture` |
| `code-review` | Check the diff against standards and the spec. | `implement`, `implement-spec` |
| `diagnosing-bugs` | Reproduce, diagnose, fix and verify a bug. | — |
| `research` | Investigate a question using primary sources. | `wayfinder` research subagents |
| `prototype` | Test an idea with throwaway code. | `wayfinder` |
| `pr` | Write the PR description. | `ship` |
| `writing-for-agents` | Write instructions for agents. | `retro` |

## Skills from ai-sdlc

| Skills                                | When                                                                         |
| ------------------------------------- | ---------------------------------------------------------------------------- |
| `start`, `worktree`, `ship`, `cleanup`, `what-next`, `task-status`        | always                                                                       |
| `sql-persistence`, `http-integration` | only in a project built as ports and adapters, and only the ones its code needs |

Invoke `start`, `ship` and `cleanup` explicitly. Ask for [task-status](../skills/core/task-status/SKILL.md)
to check the current feature’s progress, blockers, pending decisions and readiness for a PR.
It reads the current conversation and project evidence without updating records or searching
other sessions. Use `what-next` for the next prompt and [worktree](../skills/core/worktree/SKILL.md)
for checkout operations.
Start prepares the task checkout, the One run prompt prepares workers and cleanup uses
worktree exit before removal.
