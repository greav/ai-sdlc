---
name: ship
description: On explicit request, verify one feature checkout, push its reviewed changes and create or update the pull request. Leave merging and cleanup to the user.
disable-model-invocation: true
---

# Ship one reviewed change

In Codex also read `CLAUDE.md` and `CLAUDE.local.md` when present.
Explicit invocation authorizes routine checks, push and PR creation or update (including
merge requests), subject to project rules and required approvals. Use the project's host
integration. On every attempt reconcile Git, host and plan first. Resume only missing steps.
On a blocker, report completed actions, the blocker and a concrete next step. Never fix code
or tests, merge, remove worktrees or run cleanup.

## Identify the change

1. Verify the actual Git root, worktree, repository, push remote and attached feature branch.
   Allow the main checkout. Stop on detached HEAD, the default branch, uncertain ownership
   or the wrong checkout. Suggest `worktree enter <exact path>` for work elsewhere.
   Never switch implicitly.
   Use absolute paths or `git -C` for external resources. Require a clean index and tree
   including untracked files. Never stash, discard or commit pending changes.
2. Follow `docs/agents/issue-tracker.md` for plan lookup and maintenance. A standalone change
   needs no plan. Stop on inaccessible expected scratch, ambiguous matches or multi-repository plans.
3. Check any recorded PR and query the host by source repository and branch including drafts.
   Verify head, state and destination repository. Resolve target from explicit intent, open PR,
   plan row and Notes, project rules, then remote default. For stacks use the immediate unmerged
   parent. Reassess after parent merge. Stop on conflicting targets, multiple matches, host
   failure or a closed or merged PR. Never retarget or reopen. Suggest cleanup after verified merge.
4. Fetch the actual target. Inspect the proposed PR diff and commits. If empty, report PR
   state and stop. If the target advanced, reassess checks and review. Block on merge
   conflicts or unmet freshness requirements. Stop if the remote source is ahead of HEAD,
   diverged or unexpectedly missing. Never pull, rebase, reset or force-push.

If the open PR, remote tip and description already match HEAD, go straight to Verify and
report. Skip pre-push checks for record repair.

## Before publication

- Verify scope, acceptance and dependencies against actual changes and relevant records.
  Require all tickets done, including legacy tables, and blockers resolved. Even for
  publication-only criteria, stop and return the ticket to the implementer for resolution
  under tracker rules before retrying. Never repair ticket status here. Return unresolved
  investigations, unbuilt specs and missing required regression tests to implementation.
- Consider only relevant findings. For new terms or lasting decisions check the glossary or
  ADRs. Propose documentation belonging in this PR before final checks. Commit only approved
  shared documentation separately if permitted, using `domain-modeling` formats and staging
  individual files. Keep scratch, personal files and private data out of Git and PR text.
- Show source, target and commits. Verify required pre-push checks and manual approvals
  on the final diff, including documentation. Reuse verifiable results only for equivalent
  code, inputs and environment when permitted. Run missing routine checks. For costly or external
  runs without prior authorization, explain why and request approval with the command.
  Stop on missing or failed requirements unless explicitly waived where allowed. Report
  confirmed baseline failures accurately and proceed only if policy permits. Defer QA and
  CI due after publication.
- Apply Review in `docs/agents/routing.md` as a checklist only. Verify the reviewed
  range, subsequent diff, checks and resolution of material findings. Accept verified
  corrections without another review when the policy permits. Clarify missing evidence
  with the user where allowed. Stop for unresolved blockers or required decisions.
  An optional review recommendation needs no waiver.
  If required review is missing, stop and give the fresh-session Review prompt.

## Publish once

1. Recheck checkout, clean state and verified source and target tips before writing.
   Stop on changes. Push only a new or fast-forward source branch with upstream tracking.
   Skip identical tips. Confirm the remote tip matches the HEAD checked above.
2. Recheck host state, source, head and destination. Stop on unexpected changes.
   - If absent, create a Draft unless user or project specifies otherwise. Write the body
     using project conventions and `pr`. Include outcome, evidence and actual check results.
   - For an open PR, patch only stale details in the latest body. Keep its format, manual
     edits, links and checklists. Skip unchanged content. Preserve title, state, discussions,
     reviewers and metadata unless separately requested or required by policy. Always get
     explicit approval before marking ready.

## Verify and report

Verify URL, state, source, head and target on the host. Re-read any plan and record
the verified PR in the matching Implementation row or legacy location if missing.
Preserve concurrent edits and claims. Follow tracker rules without duplicating hooks.
Report sync failures separately. After uncertain writes check actual state before retrying.

Report URL, state, branches, checks, review, CI and remaining actions briefly.
Wait for CI only when required. Never claim merge readiness with outstanding checks.
Leave the checkout for feedback.

Offer optional follow-ups only after publication. Suggest where to preserve useful findings.
Check related backlog entries and index for duplicates before proposing deferred work.
Write only approved updates under project rules.
