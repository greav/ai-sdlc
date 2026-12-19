---
name: what-next
description: Recommend the next ai-sdlc action, where to run it and a ready prompt when the user asks what comes next or how to continue.
---

# Recommend the next step

Read-only. Never run tests or project code, fetch, invoke workflows, switch, claim or write.
Inspect only this task's project and its linked records. Avoid unrelated roots and broad
searches. Describe missing evidence without trying to generate it.
In Codex also read `CLAUDE.md` and `CLAUDE.local.md` when present.
Use the project's `docs/agents/routing.md`. If required guidance is missing or incomplete,
recommend setup-ai-sdlc in the active CLI. Never invent defaults.

## Identify the task

Prefer the user's explicit reference, then conversation, verified repository and checkout
ownership, then matching plan, spec, investigation or PR. An unrelated current branch
does not override an explicit task. Ask about material ambiguity. Only when idle without
a task, use the tracker's first eligible backlog item and recommend start by ID.

## Inspect only what changes the recommendation

- For a recent discussion or spec, check decisions and existing decomposition. For build
  readiness check dependencies, approved Verification, Open notes, inputs and checkout.
- On resume, match the plan's repository and branch or explicit links before legacy
  branch or slug conventions. Compare actual edits, worker activity, commits, evidence
  and remaining checks with recorded progress. Never recommend repeating verified work.
- For completed work check the original outcome, final diff coverage and PR state.
  Use the matching PR base, including stacked PRs, and the pre-change commit for scoped
  follow-ups. Flag stale refs and conflicts. Leave fetch and required binding to Build.

## Answer

Mention relevant uncommitted work first. Preserve unrelated changes. Explain the next
step and why in the user's language. Mention context, location, model or blockers only
when actionable. A fresh session asking only for guidance needs no further reset. Offer
alternatives only for a meaningful choice. Give one paste-ready English prompt when
a command is needed. For a verified task elsewhere, recommend entry by exact path.
Never restart a prepared task just to switch.
