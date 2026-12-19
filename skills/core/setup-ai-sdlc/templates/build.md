# Build

Read this guide in full before starting.
In Codex also read `CLAUDE.md` and `CLAUDE.local.md` when present.
These project rules override conflicting skill defaults.
Apply shared rules and your role only. Follow project instructions, the user's
scope and `docs/agents/issue-tracker.md`. Stop if required inputs or permissions are missing.
Never publish, change PR state, close external issues or invoke ship. Never reset, rebase,
stash, force, prune, unlock or abort another operation.

## Shared rules

- Verify physical location, Git root, repository and branch before changes. For a prepared
  checkout check the initial session before any cd, Git directory override or delegation.
  On mismatch stop and give the correct entry command. Workers verify their assigned paths.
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

## Single implementation

Keep the current model. Implement only the assigned change. Check and commit
on the intended branch. Defer the skill’s branch review until the standalone change
or last ticket is committed, then apply [Review](routing.md#review).

## Coordinator

1. Run independent ready tickets in parallel within project and resource limits.
   Serialize conflicting edits to behaviour, contracts or shared resources, even across
   files. Recheck eligibility after each integration.
2. Use the worktree skill without switching yourself. Prepare and check isolated workers
   from the verified **integration HEAD** using project setup and the helper's final
   `--check`. Default to `<integration-branch>-<NN>` and sibling `<slug>-<NN>`.
   Reuse confirmed prior work. Never silently replace a mismatched worker. On recovery,
   identify pre-existing edits including comments. Require and verify their preservation
   before merging. Never clean up a draft just to conform to style.
3. Confirm progress writes before dispatch. Pass each worker its absolute root,
   branch, starting SHA, ticket, scope boundaries, approved checks, binding requirements,
   relevant spec and evidence paths, and the shared and worker rules here. Assign separate
   output paths. Use the requested or assigned model when available, otherwise your own.
   Report fallback. Never map provider names by guesswork.
4. Verify each reported tip, base, ownership, clean state, scoped diff against its assigned
   start and checks. Stop on unrelated changes. Merge verified tips one at a time with
   `git merge --no-ff <tip>` unless project policy differs. Resolve mechanical conflicts
   preserving both intentions. Delegate complex integration if useful. Never blindly take
   one side. Pause merges for unresolved conflicts and ask about design choices.
5. Check affected behaviour and compatibility after each merge. Verify integration before
   updating progress. Run the full required suite and agreed final verification. Reuse costly
   results only for unchanged inputs when permitted. Follow [Review](routing.md#review) for the
   final integration commit. Prefer Opus for complex conflicts when available.
   Apply that policy to findings. Report remaining decisions and manual checks.
6. After successful completion and any required review, unless asked to retain, remove only temporary
   workers you created this run. Verify exact merged tip, ownership, inactivity, clean state,
   no locks or operations, and no unique files including ignored artifacts. Inspect links
   without following them. Recheck refs. Use `git worktree remove` without force then
   `git branch -d`. Keep uncertain resources and report them. Leave integration for cleanup.

## Worker

Verify assigned root, branch and starting SHA before edits, even if integration has since
advanced. Stop on unexpected differences. On recovery keep existing edits including
comments verbatim unless the task requires changing them. Test the draft as found.
Implement and test only your ticket. Commit locally. **Never merge integration into
your branch**, spawn workers, edit shared records or change shared glossary or ADRs.
Report the tip, diff scope, verification, blockers and document proposals.

## Interruption

Retain worktrees, claims, edits and evidence. Notify affected workers when possible.
Save useful failed checks and hypotheses in linked notes. Report verified progress,
blockers, surviving branches and how to resume.
