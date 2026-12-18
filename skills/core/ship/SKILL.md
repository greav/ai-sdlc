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

1. Verify the actual Git root, worktree, repository identity, push remote and attached source branch.
   Stop on the default branch, unexpected checkout or ambiguous ownership. Leave other worktrees alone.
2. Read `docs/agents/issue-tracker.md` from this repository and apply its lookup and maintenance
   rules. Check access to the actual shared scratch tree when expected. Match repository and branch
   first, then explicit links, then unambiguous legacy `Branch:` headers or slug claims. Ignore
   other repositories. A branch suffix alone cannot identify the task. Ask about competing matches.
   Stop on a multi-repository plan and preserve it and its claims.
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
2. Compare findings with `GLOSSARY.md` and `docs/adr/`. Propose missing terms and decisions
   involving hard-to-reverse trade-offs. Write accepted additions in the `domain-modeling`
   formats. Commit only approved shared documentation in its own commit if permitted. Check
   each file separately. Keep ignored and personal additions local. Never stage a whole mixed directory.
3. Check deferred work against `.scratch/backlog/`. Propose missing items and write accepted ones
   using the project's backlog rules. Keep scratch out of Git. If a backlog exists, report missing
   index rows and missing files and resolve discrepancies with the user.
4. Ask about lessons worth keeping beyond this project when relevant. Leave any transfer outside
   this repository to the user.

## Publish once

1. Run the full test suite and project-required checks, including applicable lint and type checks.
   Verify review covers the final diff or a project exemption applies. Stop on failures, missing required review or dirty state.
   Recheck the source and target, show commits and inspect the final diff against the fetched target.
   Confirm only the intended changes are included. Respect any required pre-push approvals.
2. Push only the verified source branch with upstream tracking. Never force-push. Verify the remote
   tip equals the reviewed commit. If publication is interrupted, inspect the remote and host again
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
