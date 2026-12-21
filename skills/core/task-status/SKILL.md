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

On every invocation, use tools to check the current branch, HEAD and working tree
with Git and read the matching plan if present. Read the installed `ship/SKILL.md`
prerequisites from disk each time, even on resume. Use them as a checklist only.
Leave live publication checks to ship.

Compare the actual diff and push remote with the task, acceptance criteria and
project gates. Apply the project's routing and review rules. Reuse session evidence
for checks and reviews only where it still applies. Account for later changes.
Check only the matching PR or MR through permitted read-only access if needed.
Flag discrepancies and distinguish agreed decisions from proposals.

## Answer briefly

Lead with task, stage, recorded progress if available and **ready for ship**.

- **No** if any blocker is known, even with other evidence missing. Examples include
  an unfinished ticket, a missing required push remote or a required review known to be pending.
- **Unknown** only if no blocker is known but required evidence is missing. Say what
  would resolve the uncertainty. Missing proof alone does not establish a skipped check.
- **Yes** when all applicable prerequisites are met.

For an existing PR report its verified state, pending feedback,
checks and any unpublished changes instead. Distinguish readiness to publish from
readiness to merge.

Summarize completed work, remaining blockers and gaps, and any stale records. For each
material user decision ask a concrete question, state whether it blocks publication,
and recommend an option with a reason. If evidence is insufficient, recommend how to
resolve the uncertainty. Mention alternatives only for meaningful trade-offs.
Omit empty sections. Do not generate commands or session guidance. Leave those to what-next.
