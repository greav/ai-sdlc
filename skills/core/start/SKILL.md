---
name: start
description: Start or resume one task in an isolated project checkout. Only on explicit user invocation.
disable-model-invocation: true
---

# Start one task

Use the user's arguments or a clear task from this conversation. If unclear, ask which task.
Respect scope limits and project gates. Read project instructions and `docs/agents/routing.md`
from the project root. If the guide is missing, recommend setup-ai-sdlc and stop.

Inspect relevant code, tests, history and existing work before choosing the guide's route.
For free text check titles, summaries and branches for duplicates. Ask before equating similar
work. Leave read-only questions in place. Show the task, route, reason, target and worktree
when known. Proceed without routine approval. Use the guide's native prompts and model rules.
Only Direct implements here. Respect manual skill restrictions and never invoke start yourself.

## Prepare for edits

1. Resolve required issue and approval gates first. For new work choose the target in order
   from explicit intent, existing plan, project rules, then remote default. Check existing PRs
   for conflicts. Clarify ambiguity. Fetch the intended remote branch and use its fetched
   commit as base. Never inherit an unrelated current branch.
2. Unless the user explicitly chose this checkout, isolate even trivial edits and probes.
   Choose the project branch and path, otherwise a descriptive type/slug and the harness
   location or ignored `.worktrees/<slug>/`. Inspect `git worktree list --porcelain`, branch
   history and ownership. Reuse a clean unclaimed pre-created checkout (even detached) only
   at the expected location and tip. Stop on unexpected commits, edits or occupancy.
   Never reset, stash or switch the original checkout to make room.
3. Prefer native creation if it honors the exact base, path and branch. Otherwise run the
   bundled helper from the original checkout with actual quoted values:

   ```sh
   python3 "<absolute-installed-start-directory>/scripts/worktree.py" --base "<commit>" --branch "<branch>" --path "<absolute-worktree>"
   ```

   If project setup is required first, use its creation mechanism or add `--checkout-only`
   for Git creation, then run project setup in the target. Run the normal helper to fill
   missing resources for any creation method and repeat with `--check` to verify.
   Use only needed dependencies. No implicit secret copies, costly jobs or shared services.
   Verify access to assigned inputs and bind any required issue in the intended worktree.
4. Switch the actual session natively when possible (e.g. EnterWorktree). A shell subprocess
   changing directory does not switch sessions. Without a switch, stop with a paste-ready
   idle Codex CLI `/cd <absolute-worktree>` or shell `cd '<absolute-worktree>' && claude`
   (adapt to the active CLI), plus a self-contained continuation with task, route, evidence,
   constraints, expected root and branch, checks and remaining steps. Reuse the prepared tree.
   If skills disappear after switching, offer a fresh launch there before reinstalling.
   Only an explicit user choice permits working via absolute paths from the original session.
5. Before edits, including after a restart, verify the real session location, Git root and
   branch, write permissions, applicable instructions and required skills. Stop on mismatch.
   Skip repeated setup when already verified.

## Direct

Apply just the requested low-risk edit. Verify the result and run applicable project checks.
Inspect the diff and stage only this change. Commit after checks pass and project gates allow.
Report the checkout, branch, commit and checks. No routine plan or implementation command.
Follow the guide for any required fresh post-commit review. Never publish, merge or clean up.
