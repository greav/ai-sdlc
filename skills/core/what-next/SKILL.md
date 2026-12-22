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

Use tracker lookup rules even for a direct fix. Match branch and issue ID against
`.scratch/*/PLAN.md`, including ignored files. Read matching decisions and check
existing decomposition. A directory listing cannot establish that no plan exists.
For completed work verify the original outcome and matching PR state.
Never recommend repeating verified work.

- Build or resume: compare branch, edits, commits and worker activity with progress.
  Check dependencies, approved Verification, open decisions and required inputs for the next ticket.
- Review: check the actual commit range, previous coverage and subsequent changes
  against the routing policy. Use the matching PR base (immediate parent for stacks) or the
  last independently reviewed ancestor for a focused follow-up. Flag stale refs and conflicts.
  Include the optional review command in the recommendation. Running it is the user's choice.
- Before recommending Ship, check the installed ship prerequisites against the plan
  and project rules. Any unfinished ticket blocks Ship, even for publication alone.
  Recommend resolving it per the tracker first. Never delegate ticket completion to ship.
- Cleanup: confirm the merge using the project's accepted evidence.

Leave fetch and binding to the executing workflow.

## Answer

Mention relevant uncommitted work first. Preserve unrelated changes. Explain the next
step and why in the user's language. Mention context, location, model or blockers only
when actionable. A fresh session asking only for guidance needs no further reset. Offer
alternatives only for a meaningful choice. If scope or checks need approval, present
the decision and recommendation first.
Wait for agreement before offering a prompt for affected work. Never script user consent.
Give one paste-ready English prompt when a command is needed. For a verified task
elsewhere, recommend entry by exact path.
Never restart a prepared task just to switch.
