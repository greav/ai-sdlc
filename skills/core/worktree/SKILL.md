---
name: worktree
description: Create, prepare, check, enter or leave a Git worktree when requested or required by an authorized workflow. Use for isolated worker checkouts. Ordinary coding requests do not imply isolation.
---

# Manage a linked checkout

Accept natural language or the operations below. With no request, list the current branch,
registered paths and actions, then stop. Follow project instructions.
In Codex read `CLAUDE.md` and `CLAUDE.local.md` when present. This skill needs no
tracker or plan. Never claim work, implement, publish, delete a checkout or branch, or
start another terminal. Keep global and project configuration intact.

| Operation | Result |
| --- | --- |
| create | Create or reuse, prepare, check and enter unless asked to stay. Always stay for worker creation. |
| setup | Prepare an existing linked checkout, then check it. Stay here. |
| check | Inspect the specified or current linked checkout without changes. |
| enter | Check an existing checkout and switch this session. Report missing setup before entering. |
| exit | Return this session to the main checkout, keeping all work. Skip resource setup. |

## Identify the checkout

Check `pwd -P`, `git rev-parse --show-toplevel`, `git branch --show-current` and
`git worktree list --porcelain`. Trust Git over session labels. Resolve one branch and
absolute path. Use the first worktree as main in a non-bare repository. Resolve relative
destinations from main even when working in a linked checkout. Never nest inside another
linked checkout. Ask only for ambiguity or conflicts.

- For a new branch use explicit user instructions, then caller inputs, project conventions,
  then the verified remote default for the base. Fetch the exact remote branch and use its
  fetched SHA. Honor explicit local refs or commits. Stop on fetch failure or unclear base.
  Never inherit the current branch by accident. Default to a short task-based branch and
  `.claude/worktrees/<slug>` under main, dropping the branch type prefix for the folder.
- Reuse a matching checkout or restore an existing local branch at its verified tip.
  Use that tip as the helper base for existing work. Never update it, duplicate it, stash,
  reset, force, prune, unlock or abort Git operations. If the branch is open in main,
  ask before relocating. Stop on occupied paths, stale registrations or unexpected tips.
  Adopt a pre-created detached tree only when explicitly intended, clean and at the expected tip.
- Check ownership, Git operations and locks. Allow diagnostics and leaving your own session
  under a lock. Never take over a busy or uncertain tree. A clean status alone cannot establish
  ownership. Warn about edits and preserve them on entry for resumed work. Never repurpose
  dirty trees or change resources there. Unrelated main edits may stay in main.

## Prepare and check

Locate this skill's [helper](scripts/README.md) in the original installation before switching.
Use its absolute path from the same repository, including for workers. Stop if missing.
Keep the existing skill layout. Allocate only exact local Git exclusions for approved
personal resources through the helper. Never edit ignore files or CLI settings yourself.

```sh
python3 "<absolute-worktree-skill>/scripts/worktree.py" --base "<sha>" --branch "<branch>" --path "<absolute-path>"
```

For **check** and **enter** use only the command with `--check`. For an already prepared
checkout reuse successful checks while inputs are unchanged. For creation or missing setup:

1. Preview unfamiliar setups, broad includes or unusual links with `--dry-run` and inspect
   conflicts and sensitive paths. Never infer permission to copy secrets or run costly services.
2. Normally run the command above. If project setup requires an unconfigured checkout first, run
   with `--checkout-only` instead. Use any required project creation tool in place of creation.
   For setup on an existing tree skip creation. Run required project setup against the target,
   then run the full helper after any external creation or setup to fill gaps.
3. Run with `--check` before switching or dispatch. Stop on failures. Check required inputs,
   applicable instructions and relative imports. Verify access for the next operation,
   including Git metadata in linked checkouts. Keep tracked resources local to the
   target checkout. Share existing personal scratch and skills. Never create scratch or reinstall
   skills here. See the helper guide for link and copy precedence.

## Switch the actual session

- Claude Code: use EnterWorktree with the existing absolute **path**. For exit use
  ExitWorktree with **action: keep** (find tools via ToolSearch if needed). Never use remove.
  To change linked trees, exit first. Verify main and check the old lock after exit.
  Stop on declined permission. Report any remaining lock to the caller.
- Codex CLI: give the user `/cd <absolute-path>` as a standalone command in the idle CLI
  for entry or exit. Ask them to say “Continue” in their language after switching.
  Wait, then recheck the root and required access before resuming without repeating
  setup or start. If the root is unchanged or permissions are missing and cannot be
  requested, stop and offer the fresh launch below. Never broaden permissions or retry
  the same failed switch.
- If switching fails, is unavailable or skills disappear, offer a fresh launch in the intended root:
  `codex -C '<path>'`, `cd '<path>' && claude` or `cd '<path>' && pi` (Pi unverified).
  Give a self-contained continuation with task, branch, root, checks and next action.
  Preserve permissions. Never clear context automatically.

Workers use their prepared checkout per command without switching sessions. Otherwise
stay in the assigned checkout unless the user chooses per-command access. Use `git -C`,
absolute paths or subshells for external resources. After switching, resuming or possible
directory drift, verify physical location, Git root and branch again. Check required
skills in the live session separately from files on disk. Stop on mismatch before handoff.
Report path, branch, base when relevant, setup/check result and outstanding actions briefly.
