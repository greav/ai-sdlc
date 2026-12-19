# Build prompts

Give one complete prompt using the CLI syntax and model rules in routing.md.
Fill in actual paths, checks and relevant decisions. Combine one command, the checkout
instruction and only the applicable conditions below. Omit empty placeholders.

## Checkout

Check the plan if present, Git branches and worktrees. Resolve the target before building.
Use the current checkout by default. If the task branch is checked out elsewhere, check
ownership and continue there. If the checkout is occupied, use a separate worktree under
project rules without switching the occupied checkout. Use the routing guide for requested isolation.
A context reset alone never requires start.

Include the applicable instruction in either prompt:

- Existing task branch in the intended checkout: reuse it.
- Existing branch checked out nowhere: switch to it in the free checkout before editing.
- New manual build: fetch the verified <target-branch> from its configured remote if
  applicable. Create <branch> from the latest verified tip before editing.
  Record the target in the plan if present. Commit relevant `GLOSSARY.md` and `docs/adr/`
  changes on creation unless private or ignored.
- Prepared task worktree: reuse <absolute-worktree> on <branch> for integration.
  Never create a second integration tree.

Only for a prepared task worktree, put this guard immediately after the command and task reference,
including after a reset or restart. Fill in the absolute path and branch.

```
First check the current checkout: git rev-parse --show-toplevel && git branch --show-current
Use the initial session directory. No cd, git -C, workdir override or switching first.
If verification fails or the checkout differs from <absolute-worktree> on <branch>, STOP. Report the
mismatch and give a relaunch command. Do not switch, delegate or edit.
```

## Implementation

For one change, continue in the design session if the checkout is suitable.
Use `/implement <change>`. For a plan ticket, start with fresh context and use
`/implement @<ready-ticket>`.

## One run

Use fresh context. The coordinator can stay in the current checkout.

```
/implement-spec @.scratch/<slug>/spec.md
Use the integration branch in @.scratch/<slug>/PLAN.md and confirm <target-branch>. Keep local ticket numbers out of commits.
Run independent tickets in parallel. Serialize overlapping edits. Use assigned models when available, otherwise your own.
Use the worktree skill to create or prepare each worker from the verified integration tip without switching the coordinator.
Run project setup and the worktree helper with final --check before dispatch.
Pass each worker its absolute path, branch, starting SHA and ticket.
Before edits each worker verifies its root, branch, starting commit against the integration tip,
project binding and access to instructions, skills, tickets, evidence and domain docs.
Follow project setup. Stop on mismatch. Never reset.
Only workers may use explicit per-command directories. Keep edits and tests in assigned trees.
Merge only verified work into the integration branch. Leave unrelated checkouts untouched.
Workers report glossary and ADR proposals to the coordinator. Only the coordinator edits those docs.
Only the coordinator updates the plan as tickets start and merge. Verify integration before done.
Continue eligible work and list outstanding manual checks at the end.
Use Opus for merge conflicts and final review against <target-branch> if available, else your model.
Fix only clear defects. List findings that require my decision.
```

## Conditions for either command

- Always include `Run <checks>.` For Implementation add `Do not publish.`
  For One run explicitly override publication:
  `Do not push, open a PR or draft, change PR state, close external issues or invoke ship.`
- After a commit: inspect the diff against <target-branch>. Recommend a fresh review if
  the committed changes lack required coverage.
- Plan: follow `docs/agents/issue-tracker.md`, update @<plan> and preserve open decisions.
- Tickets: use approved Verification from the ticket or spec. Pass it to workers when delegating. Ask before
  testing new, changed or unconfirmed boundaries. Leave manual checks unticked and their
  tickets in progress.
- Backlog claim: recheck <IDs> before claiming. Set Taken by to <stable slug> on creating
  or adopting the first work branch and maintain its plan per the tracker rules.
- Required issue binding: after checkout verification and before edits, reuse a matching
  binding or complete the pending binding using the project procedure. Stop on conflict or failure.
- Resume: verify prior progress against Git before edits or dispatch. Stop on missing work,
  conflicting status or unclear ownership. Preserve completed work and pending manual checks.
  For One run stop if workers are active. Dispatch only eligible todo tickets.
- For One run include the absolute worktree helper path and required project setup order.
