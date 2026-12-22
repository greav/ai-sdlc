# Build

Read this guide in full before starting.
In Codex also read `CLAUDE.md` and `CLAUDE.local.md` when present.
These project rules override conflicting skill defaults.
Apply shared rules and your role only. Follow project instructions, the user's
scope and `docs/agents/issue-tracker.md`. Stop if required inputs or permissions are missing.
Never publish, change PR state, close external issues or invoke ship. Never reset, rebase,
stash, force, prune, unlock or abort another operation.

## Shared rules

- Coordinators and single implementers verify physical location, Git root, repository
  and branch before changes. For a prepared checkout verify the initial session before
  any cd, Git directory override or delegation. On mismatch stop and give the correct
  entry command. Delegated workers follow [Worker](#worker) instead.
  Use absolute paths or subshells for shared resources. Never stage scratch or its link targets.
- In each checkout verify required issue binding before the first gated action. Reuse a
  sufficient match or follow the authorized project procedure, announcing material effects.
  Stop on conflict or unclear authority. Keep local ticket numbers out of commits.
- Use approved Verification from the ticket or spec. If tests are needed, resolve missing
  or changed boundaries **before starting that ticket**. Run required project checks.
  Preserve independent validation examples when calibrating. Check the original outcome
  when possible. Report gaps. Never weaken checks to pass.
- Pause work affected by open decisions, persistent symptoms or contradicted assumptions.
  Preserve findings and recommend a next step. Ask before changing agreed requirements,
  scope, architecture or acceptance criteria. Continue independent work where safe.

## Before building (single implementer or coordinator)

Reconcile existing work below before changing Git or scheduling work. Verify the supplied
target against the PR base (immediate parent for stacks), plan and project. Ask on conflict.
Before first build or after a pause fetch the exact remote target and verify its SHA.
Honor explicit local refs and pins. For local-only repositories verify the local target.
On fetch failure disclose stale information. Defer actions requiring fresh refs unless
the user accepts a known base. Check incoming changes for overlap or an existing fix.

Reuse the verified task branch. Never take over an occupied checkout or duplicate integration.
In a free manual checkout switch to the specified existing branch or create one from the
verified base. Recheck backlog claims on creation or adoption. Record target and claim
per tracker. Commit relevant tracked glossary and ADR changes on the task branch.

Before any fast-forward run `git status --porcelain --untracked-files=all --ignore-submodules=none`
in the **task checkout**. Any output, even unrelated untracked files, forbids automatic
updates. Stop for locks, unfinished operations, active workers or ignored files at risk.
Only at first build before dispatch, on an idle clean unpinned branch strictly behind
the verified target with no unique commits, run `git merge --ff-only <sha>`. Recheck
HEAD, instructions, assumptions and affected resources (worktree check/setup if needed).
Keep divergent history intact. Never sync target during active implementation.

## Resume before dispatch or edits

Reconcile plan, verification, changes, commits, worktrees and active sessions. Match
ownership and original base using evidence beyond names. Ask if uncertain. Never take over
active work, dispatch into an active run or duplicate a ticket.
Stop for unfinished Git operations and agree how to finish them first.

| Confirmed state | Next action |
| --- | --- |
| Integrated, even if recorded todo | Verify results, repair stale progress and skip implementation. Never require a new commit. |
| Done but evidence missing | Investigate before trusting, rerunning or changing status. |
| Worker commit awaiting merge | Verify scope and integrate the existing result using the coordinator merge rules. |
| Interrupted edits | Preserve and continue in that tree after confirming ownership and permission to resume. |
| In-progress but empty | After the prior worker ended, check for unique work including local artifacts. Once unblocked retry directly or return to todo if deferring. |
| Only manual checks outstanding | Keep in-progress and request results. |

## Progress (single implementer or coordinator only)

Before ticket edits or dispatch, mark the ticket in-progress in the shared plan and
re-read to confirm. On failure stop before code edits, commits or dispatch.
Mark done only after committing on the integration branch and passing approved checks.
No target merge or PR is needed. Re-read updates. Leave outstanding manual checks unticked and tickets in-progress.
The coordinator alone maintains shared records and domain docs during parallel work.

Before the final reply or a pause, follow [Implementation summary](routing.md#implementation-summary).
In existing plan Notes record checks by commit and any deferred review. For each
completed round keep the base and reviewed HEAD, isolation, Standards and Spec results,
material findings, fix commits, verification and remaining risks. Preserve prior coverage.

## Single implementation

Keep the current model. Implement only the assigned change. Check and commit
on the intended branch. Defer the skill’s branch review until the standalone change
or last ticket is committed, then apply [Review](routing.md#review).

## Coordinator

1. Run independent ready tickets in parallel within project and resource limits.
   Serialize conflicting edits to behaviour, contracts or shared resources, even across
   files. Recheck eligibility after each integration.
2. Stay in integration. Use the worktree skill to prepare one sibling checkout per
   worker. Pin each new worker to the current **integration HEAD** SHA after its
   dependencies land. Default to `<integration-branch>-<NN>` and sibling `<slug>-<NN>`.
   For recovery reuse the verified worker tip and preserve existing edits and comments.
   Before dispatch require the helper's `--check` and exact HEAD match to the assigned
   SHA (the helper checks ancestry). Stop on a mismatch.
3. Confirm progress writes. Launch ordinary subagents without native worktree creation
   (omit Claude's `isolation: worktree`). Explicitly allow per-command access to the
   prepared checkout even if the worker starts in integration. Pass its absolute root,
   branch, starting SHA, ticket, scope boundaries, approved checks, binding requirements,
   relevant spec and evidence paths, and the shared and worker rules here. Assign separate
   output paths. Use the requested or assigned model when available, otherwise your own.
   Report fallback. Never map provider names by guesswork.
4. Verify each reported tip, base, ownership, clean state, scoped diff against its assigned
   start and checks. Confirm draft preservation and stop on unrelated changes.
   Merge verified tips one at a time with `git merge --no-ff <tip>` unless project
   policy differs. Resolve mechanical conflicts preserving both intentions. Delegate
   complex integration if useful, preferably to Opus when available. Never blindly
   take one side. Pause merges for unresolved conflicts and ask about design choices.
5. Check affected behaviour and compatibility after each merge. Verify integration before
   updating progress. Run the full required suite and agreed final verification. Reuse costly
   results only for unchanged inputs when permitted. Apply [Review](routing.md#review)
   to the whole integration branch against the verified target, including commits
   predating worker dispatch.
6. After successful completion and any required review, unless asked to retain, remove only temporary
   workers you created this run. Verify exact merged tip, ownership, inactivity, clean state,
   no locks or operations, and no unique files including ignored artifacts. Inspect links
   without following them. Recheck refs. Use `git worktree remove` without force then
   `git branch -d`. Keep uncertain resources and report them. Leave integration for cleanup.

## Worker

Your initial cwd may be integration. Use absolute file paths, `git -C <assigned-root>`
and run other commands in that directory via workdir or a subshell. Before editing,
verify the assigned physical path, Git root, branch and exact starting SHA there.
If any differ or access fails, stop and report to the coordinator. Never switch, reset
or advance the checkout to match. On recovery test the draft as found and preserve
existing edits and comments verbatim unless the task requires changing them.
Implement and test only your ticket. Commit locally. **Never merge integration into
your branch**, spawn workers, edit shared records or change shared glossary or ADRs.
Report the tip, diff scope, verification, blockers and document proposals.

## Interruption

Retain worktrees, claims, edits and evidence. Notify affected workers when possible.
Save useful failed checks and hypotheses in linked notes. Report verified progress,
blockers, surviving branches and how to resume.
