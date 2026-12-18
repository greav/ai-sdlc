---
name: cleanup
description: On explicit request, verify one merged task, preview removals and wait for confirmation before cleaning up its checkout, branches and records.
disable-model-invocation: true
---

# Clean up one merged task

Start from either checkout. Read project instructions and `docs/agents/issue-tracker.md` in
the active repository. Keep discovery read-only. On uncertainty stop and explain what must
be verified. Never switch or pull the main checkout to remove a separate tree.

## Resolve the task and leave its checkout

1. Inspect `git worktree list --porcelain`, the actual root, branch, repository and remotes.
   Identify the main checkout and real shared scratch root. Use the explicit backlog ID,
   external issue key, slug or current feature. From main without a clear task, ask.
2. Follow exact links and claims. Match plans by repository and branch first, then explicit
   links and unambiguous legacy `Branch:` headers or slug claims. A standalone fix may have
   no plan. Ignore same-name branches and records in other repositories. A tracker key or
   branch suffix alone cannot establish ownership. Ask on competing matches. Stop on a
   multi-repository plan and preserve its records and claims.
3. Move the actual session to the main checkout before removal. If it is inside a candidate
   path and cannot move natively, stop with an exact directory switch or relaunch command and
   continuation naming the repository, task, branch and remaining checks. A shell subprocess
   changing directories does not move the session. Verify the session location after switching.
   Never remove the main or active checkout or a branch still checked out elsewhere.

## Prove that removal is safe

- Fetch the exact target without updating any checkout. Use the host integration to verify
  the merged PR, source and target repositories and branches, original PR head commit and
  merge result on the target. Stop for open, closed-unmerged, missing, ambiguous or unavailable
  evidence. Compare local feature tip and checkout HEAD with the recorded PR head, **including
  for squash merges**. The squash commit is a different object. Verify the host's merge result
  is in the target history. Stop on mismatch or unique work. Inspect any remaining remote
  source tip separately. Never infer a merge from an absent branch.
- Inspect the selected checkout, not unrelated edits in main. Check staged, unstaged, untracked
  and submodule changes (`git status --porcelain --untracked-files=all --ignore-submodules=none`).
  Inventory ignored files separately (`git ls-files -z --others --ignored --exclude-standard`)
  and inspect hidden directories, nested repositories and links without following them.
  Stop for changes, unique ignored data, inaccessible files, uncertain copies, broken or
  unsafe links, worktree locks, ongoing Git operations or signs of another active session.
  Distinguish verified shared links and identical disposable copies from local-only data.
  Ensure no retained link target lives inside the removal set.
- Independently verify exclusive ownership of documents. Inspect the exact task folder and
  backlog rows whose `Taken by` matches its stable slug. Verify resolved items against the
  merged change and acceptance evidence. Keep unresolved items and propose releasing them.
  Search outside the removal set for inbound links, relative paths, dependencies and references
  to affected records in shared scratch and project docs. Preserve shared or referenced records.
  Stop on uncertain ownership or if removal would break references. Never traverse a task
  folder symlink to delete its target.

## Preview once and wait

Present one concrete preview identifying the repository, merged PR, verified commits, exact
checkout paths, ignored entries, links and retained targets, branches, task files, backlog
rows and files to remove or release, and everything relevant to retain. Preserve remote branches
under retention rules. When policy is silent, retain by default unless the user explicitly
opts into deletion. Only include a permitted remote deletion for the verified source tip.
Ask for explicit confirmation of this preview and wait. On refusal or cancellation change
nothing. A cleanup invocation alone is not confirmation.

## After confirmation

1. Repeat the checks and compare against the preview, including session location, host state,
   refs, working files, ignored contents, links, shared records, claims and references. If
   anything material changed, stop without removal. A stale confirmation cannot be reused.
2. From main remove only the confirmed linked tree with `git worktree remove` without force.
   Never follow links or delete their targets. Recheck retained targets and branch ownership.
   Delete only the confirmed local feature branch. Prefer safe deletion. If squash ancestry
   prevents it, reverify the exact PR head and merged result, then use a guarded deletion
   `git update-ref -d "refs/heads/<branch>" "<verified-head>"` only for that unchecked-out branch.
3. Delete a remote branch only if included and confirmed. Verify repository and tip again
   and require a conditional deletion matching that tip. Never prune unrelated refs.
4. Re-read shared files before targeted edits. Remove only confirmed exclusively owned task
   files and their empty task directory. Keep the shared scratch root. Remove confirmed resolved
   backlog files with their rows. Release confirmed unfinished claims to `—` without changing
   their files, priority, order or numbering. Preserve other claims and concurrent edits.
5. Verify the result including retained paths and refs. On any failure stop immediately.
   Report what changed, what remains and any partial completion.
