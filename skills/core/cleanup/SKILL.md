---
name: cleanup
description: On explicit request, verify one merged task, preview removals and wait for confirmation before cleaning up its checkout, branches and records.
disable-model-invocation: true
---

# Clean up one merged task

## 1. Identify the task

Read project instructions and apply `docs/agents/issue-tracker.md` lookup rules. Inspect the
actual root, repository, remotes, `git worktree list --porcelain` and shared scratch location.
Resolve the supplied backlog ID, issue key, slug or current feature. Ask if unclear. A fix may
lack a plan. A key or branch suffix alone cannot prove ownership. Stop on multi-repository plans.

## 2. Verify merge and local state

- Fetch the exact target without updating a checkout. Verify one merged PR with the host,
  both repositories and branches, original PR head and merge result in the target history.
  Match the local feature tip and any feature checkout HEAD to the original head, including
  after squash or rebase. Require host evidence linking rewritten commits to the merged PR.
  Stop on missing or conflicting evidence, unique work or uncertain ownership.
- Leave unrelated checkouts alone. Block changes to dirty, locked or busy checkouts. Check
  `git status --porcelain --untracked-files=all --ignore-submodules=none`, Git operations
  and other sessions. Never overwrite ignored files during switch or update.
- Before removing a worktree, inventory `git ls-files -z --others --ignored --exclude-standard`,
  hidden files, nested repositories and links without following them. Allow verified shared
  links, identical disposable copies and reproducible dependencies, caches or build outputs
  verified by contents and project setup. Names alone prove nothing. Stop for unique data,
  unknown or inaccessible files, unsafe links or changes in the task checkout.
- Check exclusive ownership of the task folder and backlog rows claimed by its stable slug.
  Verify completion against the merged change and acceptance evidence. Ask only about ambiguous
  outcomes. Check shared scratch and project docs for inbound links, relative references and
  dependencies. Keep the entire referenced task folder and any referenced records, including
  dependencies of retained files. Skip any tree removal that would destroy retained data or
  link targets. Independent cleanup may proceed.
- Follow remote retention rules. Unless prohibited, propose deletion of an existing task-owned
  source branch only if its tip matches the PR head and no open PR targets it in that repository.
  Keep protected, shared or uncertain refs. Never delete a default or target branch.

## 3. Preview and confirm

If inside the linked tree to remove, use the worktree skill's exit operation to return
to main, preserving the tree. A lock held by this very session permits this exit only.
For a manual switch pause and resume with the same task. Verify the physical main root
and recheck Git locks and ownership before preview. If exit fails or a lock remains,
stop without partial cleanup. Keep the plan and all task records until Git cleanup succeeds.
Use absolute paths or git -C for other checkouts.

Show one compact preview with repository, PR, head and merge result on target, proposed switch and update,
exact worktree and branch names (including remote), task folder and file count, backlog IDs
to delete or release, and retained paths and reasons. Group generated files by directory.
Wait for explicit confirmation of this preview. On refusal change nothing.

## 4. Remove confirmed resources

Repeat the checks against the preview, including session location, refs, host, files, ignored
contents, links, references and claims. On material change stop and refresh the preview.
Perform only confirmed actions. Stop immediately on failure.

1. **Manual build in main:** if on the feature branch, switch to the default branch only when
   clean, free and safe. Once on default (including if already there), use `git pull --ff-only`
   from its verified upstream when safe. Skip unsafe updates. Never switch off unrelated work.
   **Separate worktree:** never switch or pull main. From main use `git worktree remove`
   without force. If Git reports an untracked link, stop and report it. Never remove main,
   an active tree or a retained link target.
2. Recheck branch ownership and tip. Never delete a checked-out branch. Prefer `git branch -d`.
   If ancestry prevents deletion after verified squash or rebase, reverify the merge and use
   `git update-ref -d "refs/heads/<branch>" "<verified-head>"` for that branch only.
3. For confirmed remote deletion, recheck repository, tip and open PR targets. Bind deletion to
   the verified tip with `git push --force-with-lease=refs/heads/<branch>:<verified-head> <remote> :refs/heads/<branch>`.
   Never retry without the lease or prune unrelated refs.
4. Re-read shared records before editing. Remove only confirmed, exclusively owned task files
   and their empty directory. Never traverse symlinks or remove shared scratch. Delete confirmed
   resolved backlog files with their rows. Release confirmed unfinished claims to `—`, preserving
   files, order, priorities, numbers and concurrent edits. Leave external issues untouched.

## 5. Report

Verify retained paths and refs as well as removals. Report changes, skips and partial failures.
