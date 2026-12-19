---
name: task-status
description: Report progress, blockers, pending user decisions and PR or MR readiness when asked about the current task. Use for “Is this feature ready for an MR?” or “What’s left on this fix?”. For a next-step prompt use what-next.
---

# Report on the current task

Only when asked. Read-only. Never run project code, tests, fetch, invoke other workflows,
publish or update files, plans, claims or trackers. Do not read other sessions or scan
other worktrees or the backlog. Use the user's language.

## Establish scope

Identify one task from the current conversation and verified checkout. Check applicable
project instructions, including `CLAUDE.md` and `CLAUDE.local.md` in Codex. If ambiguous,
ask which task. Use `docs/agents/issue-tracker.md` for matching records when available.
A standalone fix may have no plan. Distinguish the session's assignment from the whole
feature, including other tickets and acceptance criteria.

## Reconcile evidence

- Compare relevant decisions, plan, spec, tickets and findings with branch, HEAD, local
  edits, configured publication remote and available check and review results. Use project routing for the stage.
  Check only the matching PR or MR through permitted read-only access if needed.
- Flag discrepancies. Prefer newer verified evidence for the same inputs over stale
  notes. Never treat proposals as decisions or an old review as covering later changes.
  Missing evidence means unconfirmed, never claim a check was skipped without proof.
  A missing required push remote is a blocker. Distinguish optional follow-ups.
- Read the installed ship skill as a checklist only. Apply its readiness criteria and
  project gates to the final diff. Leave live publication checks to ship. If a mandatory
  fact cannot be established, say what would verify it. Never assume success from a
  clean tree, completed session or ticket count alone.

## Answer briefly

Lead with task, stage, recorded progress if available and **ready for ship**:
**No** for any known blocker, otherwise **Unknown** for missing required evidence,
otherwise **Yes**. For an existing PR report its verified state, pending feedback,
checks and any unpublished changes instead. Distinguish readiness to publish from
readiness to merge.

Summarize completed work, remaining blockers and gaps, and any stale records. For each
material user decision ask a concrete question, state whether it blocks publication,
and recommend an option with a reason. If evidence is insufficient, recommend how to
resolve the uncertainty. Mention alternatives only for meaningful trade-offs.
Omit empty sections. Do not generate commands or session guidance. Leave those to what-next.
