---
name: start
description: Start or resume one task in an isolated project checkout. Only on explicit user invocation.
disable-model-invocation: true
---

# Start one task

Use the user's arguments or a clear task from this conversation. If unclear, ask which task.
Respect scope limits and project gates. Read project instructions and `docs/agents/routing.md`
from the project root. If the guide is missing, recommend setup-ai-sdlc and stop.

## Resolve one outcome

Read `docs/agents/issue-tracker.md` from the active repository root for plan lookup, backlog
and maintenance rules. Interpret natural language and hints such as `--diagnose`. Explicit limits
win over `--auto`. Clarify contradictory instructions first.

- Resolve backlog IDs through `.scratch/backlog/BACKLOG.md`. For `next`, scan eligible rows
  in priority order, checking blockers and claims as you go. Report if none qualify. For
  explicit IDs check dependencies, claims and Related items before taking work.
- Resolve tracker IDs and URLs via the project integration. If unavailable, immediately state
  what could not be verified, what can continue locally and what is blocked. Continue permitted
  local work only. Never infer absence or create duplicates. If a required issue is genuinely
  missing, suggest candidates and let the user choose or approve creation. Respect project
  ordering and approval gates. No automatic transitions or external subtasks.
- Follow exact links from item, issue, plan, ticket, investigation or spec to relevant records
  and Git work. Search narrowly. A shared issue key alone cannot identify a task. Confirm
  multiple references describe one outcome before claiming. For independent tasks suggest
  separate sessions and ask which to start. For another required repository report the
  dependency and ask whether a separately verifiable local task can proceed.

Use tracker requirements, agreed spec, plan decisions, investigation evidence and backlog
context within the requested scope. Ask about material conflicts. Inspect code, tests and history.
For free text check titles, summaries and branches for duplicates. Ask before equating similar
work. Leave read-only questions in place. Show the task, route, reason, target and worktree
when known. Proceed without routine approval. Use the guide's native prompts and model rules.
Only Direct implements here without a specialist skill. Respect manual skill restrictions and never invoke start yourself.

## Resume before creating anything

Apply the tracker document's repository and branch lookup rules. Verify claims, worktrees,
commits and actual PR status. Resume at the last verified stage. For merged work offer Cleanup,
clarifying the issue link if symptoms persist. Preserve dirty or occupied trees and ask about
uncertain ownership or interrupted work. Never restart workers automatically.

Reuse the existing checkout. Restore a missing one only from the verified existing branch
using its current tip for the helper base. Never recreate it from today's target or silently
replace a missing branch. If Git still registers a missing path, stop automatic recovery.
Check the exact registration, locks, mounts, possible moves, worktree index and active sessions
with the user. Repair a moved checkout at its real location. Only after manually verifying the
path is gone and no work or session depends on it, obtain approval to remove that single stale
registration with `git worktree remove "<missing-path>"` from main. If Git refuses, stop.
Never prune globally or force reuse. Recheck the branch tip and registrations before retrying.
Reuse the stable scratch folder even after late issue binding.
Record confirmed issue IDs on existing items and plans when linked, including on resume.
An external issue alone creates neither a backlog item nor a plan.

## Design and build handoff

For planning alone defer isolation until project edits. When taking on a known task with
branch prerequisites settled, prepare the integration worktree before interviewing. Reuse
prior findings, decisions, specs and tickets. Do not decompose again on resume.

Use the routing guide's readiness and invocation rules. Ask focused questions directly.
Run eligible specialist stages within scope.
Summarize agreement after an interview. For manual stages give the guide's next prompt and
stop. Invoking it confirms the route. Never run it for the user, even with `--auto`.

When ready to build, hand off in a fresh session in the prepared tree. Include the actual
Implementation or One run prompt in the switch instructions, even if this session cannot
switch. Leave worker creation and merging to the one-run coordinator.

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
3. If records are needed ensure the main checkout's ignored `.scratch/` exists before linking.
   Prefer native creation if it honors the exact base, path and branch. Otherwise run the
   bundled helper from the original checkout with actual quoted values:

   ```sh
   python3 "<absolute-installed-start-directory>/scripts/worktree.py" --base "<commit>" --branch "<branch>" --path "<absolute-worktree>"
   ```

   As soon as the work branch exists or is adopted, follow the backlog rules to recheck
   and claim agreed backlog items with one minimal plan. Stop on competing claims.

   If project setup is required first, use its creation mechanism or add `--checkout-only`
   for Git creation, then run project setup in the target. Run the normal helper to fill
   missing resources for any creation method and repeat with `--check` to verify.
   Use only needed dependencies. No implicit secret copies, costly jobs or shared services.
   Verify access to assigned inputs and resolve relative instruction imports from their actual
   locations in the target, including nested references outside the helper's supported paths.
   Report missing or inaccessible imports and stop before edits until resolved.
4. Switch the actual session natively when possible (e.g. EnterWorktree). A shell subprocess
   changing directory does not switch sessions. If the user must switch, stop and offer
   `/cd <absolute-worktree>` in an idle CLI that supports it. If switching fails (including
   a permission profile conflict) or skills disappear, offer a fresh launch before reinstalling:
   `codex -C '<absolute-worktree>'` or `cd '<absolute-worktree>' && claude`. Keep permissions
   intact. Include a continuation with task, route, evidence, constraints, expected root
   and branch, checks, remaining steps and any pending binding (issue key and project procedure).
   Reuse the prepared tree.
   Only an explicit user choice permits working via absolute paths from the original session.
5. Before edits, including after a restart, verify the real session location, Git root and
   branch, write permissions, applicable instructions and required skills. Stop on mismatch.
   For explicitly authorized per-command work, verify the same details in the assigned
   directory. Skip repeated setup when already verified.
6. Bind the confirmed issue only if required, in that verified worktree before implementation.
   Check for an existing binding first. Reuse a match and stop on a conflict. If verification
   or binding fails, report what remains blocked.

## Investigation and diagnosis

Follow the guide's scope and stopping rules. Isolate instrumentation before writing probes.
For diagnosis use the selected skill within scope or investigate directly if necessary
to avoid an unintended fix. For an authorized full cycle include a regression test, fix and
verification. Always remove temporary probes, preserving unrelated edits. Report evidence,
cause or remaining uncertainty. Save useful findings per tracker rules in shared scratch.
Reading or saving findings alone needs no branch or claim. Reassess on material discoveries.
After exploration or diagnosis, continue only when requested or permitted by `--auto`.

## Direct

Apply just the requested low-risk edit. Verify the result and run applicable project checks.
Inspect the diff and stage only this change. Commit after checks pass and project gates allow.
Report the checkout, branch, commit and checks. No routine plan or implementation command.
Follow the guide for any required fresh post-commit review. Never publish, merge or clean up.
