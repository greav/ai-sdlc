---
name: cleanup
description: On explicit request, verify one merged task, preview removals and wait for confirmation before cleaning up its checkout, branches and records.
disable-model-invocation: true
---

# Clean up one merged task

## 1. Identify the task

In Codex also read `CLAUDE.md` and `CLAUDE.local.md` when present.
Read project rules and verify the actual Git root, repository and branch. Resolve the
supplied backlog ID, issue key or slug. Without one use the current feature or verified
session context. Otherwise ask for an ID before searching for tasks.

Check remotes, `git worktree list --porcelain` and shared scratch. Follow
`docs/agents/issue-tracker.md` for plan lookup. A fix may lack a plan. Never infer ownership
from a key or suffix alone. Stop on multi-repository plans. Skip verified absences on
each run. If nothing remains, report it and stop.

## 2. Verify merge and local state

Verify the exact target. Fetch remote targets without updating a checkout.

- **PR:** verify one merged PR on the host, both repositories and branches, original head
  and merge result in target history. Require host linkage for squash or rebase.
- **Direct merge:** only when the project allows it and no PR applies, verify the original
  feature tip is an ancestor of the target with `git merge-base --is-ancestor`.
  Never substitute this for missing, unavailable or conflicting PR evidence.

Match surviving feature branch and task checkout HEAD to the verified tip. Stop on
uncertain ownership, missing proof or conflicts. Never offer to discard unmerged work,
even with confirmation.

- Leave other checkouts alone. Warn about identified leftover worker trees without
  proposing removal. Stop for dirty, busy or locked task trees except for session exit. Check
  `git status --porcelain --untracked-files=all --ignore-submodules=none`, Git operations
  and other sessions. Never overwrite ignored files during switch or update.
- Before removing a worktree, inventory `git ls-files -z --others --ignored --exclude-standard`,
  hidden files, nested repositories and links without following them. Allow verified shared
  links, identical disposable copies and reproducible dependencies, caches or build outputs
  verified by contents and project setup. Names alone prove nothing. Unique ignored data,
  unknown or inaccessible files, unsafe links or changes in the task checkout block the
  entire cleanup. Stop before preview and preserve the plan and backlog.
- Check exclusive ownership of the task folder and backlog rows claimed by its stable slug.
  Verify completion against the merged change and acceptance evidence. Ask only about ambiguous
  outcomes. Check shared scratch and project docs for inbound links, relative references and
  dependencies. Keep the entire referenced task folder and any referenced records, including
  dependencies of retained files. Skip any tree removal that would destroy retained data or
  link targets. Retaining referenced records alone need not block other safe removals.
- Follow remote retention rules. Unless prohibited, propose deletion of an existing task-owned
  branch only at the verified tip with no open PR targeting it in that repository.
  Keep protected, shared or uncertain refs. Never delete a default or target branch.

## 3. Preview and confirm

From the tree being removed, use the worktree skill’s exit operation to return to main
and keep the tree. Tolerate this session’s own lock only during exit. After a manual
switch resume the same task. Verify physical main root, ownership and locks before
preview. On failed exit or remaining lock stop without partial cleanup. Use absolute
paths or `git -C` for other checkouts.

Preview only remaining actions in one compact list. Show repository, target, PR or direct
merge evidence, feature and merge SHAs, switch/update, exact worktree and branch names
(including remote), task folder and file count, backlog deletions and releases, retained
paths and reasons. Group generated files. For otherwise disposable scratch, name unique
findings, calibration, reports, reproductions or decisions that deletion would lose.
Include them in the proposed removal with that warning. Offer to keep them on request.
Never auto-archive. Wait for explicit approval of this preview even on retries.

## 4. Remove confirmed resources

Repeat the checks against the preview, including session location, refs, host, files, ignored
contents, links, references and claims. On material change stop and refresh the preview.
Perform only confirmed actions in order. Stop immediately on failure.

1. **Manual build in main:** if on the feature branch, switch to the default branch only when
   clean, free and safe. Update default via `git pull --ff-only` only from a
   verified upstream when safe. Never switch off unrelated work.
   **Separate worktree:** never switch or pull main. From main use `git worktree remove`
   without force. If Git reports an untracked link, stop and report it. Never remove main,
   an active tree or a retained link target.
2. Recheck branch ownership and tip. Never delete a checked-out branch. Prefer `git branch -d`.
   If ancestry prevents deletion after verified squash or rebase, reverify the merge and use
   `git update-ref -d "refs/heads/<branch>" "<verified-head>"` for that branch only.
3. For confirmed remote deletion, recheck repository, tip and open PR targets. Bind deletion to
   the verified tip with `git push --force-with-lease=refs/heads/<branch>:<verified-head> <remote> :refs/heads/<branch>`.
   Never retry without the lease or prune unrelated refs.
4. Re-read shared records. Delete confirmed resolved backlog items with their rows. Release
   unfinished claims to `—`. Keep partial items intact and suggest clarifying remaining work.
   Preserve order, priorities, numbers and concurrent edits. Verify updates before proceeding.
   Leave external issues untouched.
5. Delete confirmed, exclusively owned task files, `PLAN.md` last. Remove empty task
   directories only. Never follow links or delete shared scratch.

## 5. Report

Verify removals and retained resources. Report changes, skips, partial failures and the
active checkout and branch.
