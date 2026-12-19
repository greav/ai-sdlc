---
name: ship
description: On explicit request, verify one feature checkout, push its reviewed changes and create or update the pull request. Leave merging and cleanup to the user.
disable-model-invocation: true
---

# Ship one reviewed change

Run only on explicit user request. Work in the verified feature checkout throughout. Use the
project's host integration for pull requests (including merge requests, called PRs below).
Follow project instructions, publication gates and tracker rules. Stop on failed or missing
evidence. Report what is blocked and any actions already completed.

## Identify the change before publishing

If the task is in another verified checkout, stop and suggest worktree enter with its
exact path. Never switch implicitly. Use absolute paths or git -C for external resources.
Recheck the root and branch after any possible directory change.

1. Verify the actual Git root, worktree, repository identity, push remote and attached source branch.
   Stop on the default branch, unexpected checkout or ambiguous ownership. Leave other worktrees alone.
2. Apply the plan lookup and maintenance rules in this repository's `docs/agents/issue-tracker.md`.
   Verify access to shared scratch when expected. A branch suffix alone cannot identify a task.
   Stop on multi-repository plans and preserve their claims.
3. Verify dependencies and acceptance against the actual changes, tracker and available records.
   Check every ticket including legacy tables without headings. Require all tickets done, blockers
   resolved and checks completed or explicitly waived where permitted. Name unfinished items and
   return to the build session. A verified simple fix can ship without tickets or a plan. An
   unresolved investigation, unbuilt spec or plan awaiting decomposition cannot. Ask when unclear.
4. Check any recorded PR and query the host by source repository and branch, including drafts.
   Verify state, head, destination repository and target. Resolve the target from explicit intent,
   plan row and Notes, project rules, then remote default. Use the immediate parent for a stack.
   Stop on host failure, multiple matches, conflicting targets, closed or merged work, or unexpected
   remote commits. Never silently retarget or reopen. Fetch the actual target and check that the
   proposed change is present and in scope.
5. Require a clean working tree and index including untracked files. Show unexpected changes and
   stop. Never stash, discard or commit them.

## Keep what should outlive the feature

1. **Review the evidence.** Read relevant investigation findings, plan Notes, spec and ticket files
   when present. Identify evidence worth preserving, regression coverage, terms, decisions and follow-ups.
   Propose useful changes. Respect project approvals, privacy and ownership. Never publish scratch,
   private data or local-only files. If a needed regression test is missing, return to implementation.
2. For new terms or lasting decisions, compare findings with `GLOSSARY.md` and `docs/adr/`.
   Propose missing terms and hard-to-reverse trade-offs. Write accepted additions in the `domain-modeling`
   formats. Commit only approved shared documentation in its own commit if permitted. Check
   each file separately. Keep ignored and personal additions local. Never stage a whole mixed directory.
3. Check only related backlog entries and their index rows. Look for duplicates before proposing
   deferred work. Write only approved updates under the project's backlog rules.

## Publish once

1. Inspect the final diff against the fetched target, including any approved documentation.
   Show the source, target and commits. Confirm only the intended changes are included.
   - Run project-required checks. Reuse passing results only when project rules permit it and
     they verifiably cover the same code, inputs and relevant environment. Otherwise rerun them.
   - Verify review covers the final diff unless exempt. If evidence is missing, ask whether
     the user has reviewed or had this version reviewed. Accept confirmation where project
     rules allow it. If review is outstanding, return to review.
   - Respect required pre-push approvals. Recheck the source and target. Stop on failed checks, missing required evidence,
     a dirty checkout or a change to the verified source or target.
2. Push only the verified source branch with upstream tracking. Never force-push. Verify the remote
   tip equals the verified commit. If publication is interrupted, inspect the remote and host again
   before retrying.
3. Recheck the host for the exact source and destination before creation. Reuse the matching open
   PR, including a draft, and update its description preserving reviewers' context and unrelated
   edits. Create one only after confirming none exists. Follow project policy for new drafts.
   Describe the outcome, evidence and checks using the project's PR conventions and `pr` skill.
   Include no scratch paths, local links or private details.
4. Verify the PR URL, source, head, target and state with the host. When a plan exists, re-read
   it and record the verified PR reference in the matching Implementation row, or use the existing
   legacy format. Preserve concurrent changes and claims. Create no plan just for publication.
5. Report the URL and status. Keep an existing draft in Draft. If policy permits marking it ready,
   ask before removing Draft and wait for explicit approval. Leave the checkout for feedback.
   Never merge, remove worktrees or run cleanup.
