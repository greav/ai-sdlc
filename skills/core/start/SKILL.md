---
name: start
description: Start or resume one task in an isolated checkout, or recommend the next backlog item. Only on explicit user invocation.
disable-model-invocation: true
---

# Start one task

Use the user's arguments or a clear task from this conversation. If unclear, ask which task.
Respect scope limits and project gates. Read project instructions and `docs/agents/routing.md`
from the project root. If the guide is missing, recommend setup-ai-sdlc and stop.

## Resolve one outcome

Read `docs/agents/issue-tracker.md` from the active repository root for plan lookup, backlog
and maintenance rules. Use the user’s wording to determine scope. Clarify conflicts first.

**Only for `/start next`:** Ignore any task from the conversation. Use the tracker’s
priority rules to find the first eligible backlog item. Skip blocked or claimed items.
Show its ID, title, reason and the CLI-specific command to start it, or report that none
qualify. Stop here. Never claim, write files, create a branch or worktree, or begin the task.

- Resolve backlog IDs through `.scratch/backlog/BACKLOG.md`. Check dependencies, claims
  and Related items before taking work.
- For a bare slug like `export`, look for an exact task folder `.scratch/export/` before
  treating it as free text. Resume only an unambiguous match in this repository. Ask if it
  conflicts with another reference. Exclude shared directories such as `.scratch/backlog/`.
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
For an obvious Direct request in free text, check the
current branch, worktrees and obvious conflicts. For larger changes or unexplained bugs,
search relevant titles, summaries and branch names without loading the entire backlog or
all plans. Ask before treating similar work as the same task. Leave read-only questions in place.
Show the task, route, reason, target and worktree
when known. Proceed without routine approval. Use the guide's native prompts and model rules.
Only Direct implements here without a specialist skill. Respect manual skill restrictions and never invoke start yourself.

## Resume before creating anything

Apply the tracker's lookup rules. Verify claims, worktrees, local changes, commits and PR
state. Use the routing guide's project state and readiness rules to resume at the last
verified stage. Resolve status-only requests before preparing a checkout.

- Reuse the existing task worktree. Stop for a lock, unfinished Git operation or another
  active session. A clean tree or an in-progress ticket alone cannot establish ownership.
  Clarify uncertain activity. Never restart workers automatically.
- For interrupted edits, show the affected files and ticket. If they belong to this task
  and the prior session has ended, ask before continuing in place unless the user
  already requested resuming those edits. Preserve the edits and include them in any handoff.
  Verify setup, root, branch, resources and permissions in place. The helper requires a clean tree.
  Stop if setup is incomplete or ownership is unclear.
- If the task branch is open in main and edits are needed, offer a separate worktree or
  continuation in main. Honor an explicit choice. Only release the branch by switching
  main to the default branch after the user chooses relocation and main is clean and idle.
- Recreate a removed worktree from the verified existing branch tip, using it as the helper
  base. If Git still registers a missing path, stop and report the conflict. Never prune or
  force reuse. If a previously used branch is missing, check remotes, PR and history before
  asking how to recover it. Never silently replace it from the target.

Reuse the stable scratch folder even after late issue binding.
Record confirmed issue IDs on existing items and plans when linked, including on resume.
An external issue alone creates neither a backlog item nor a plan.

## Design and build handoff

For planning alone defer isolation until project edits. When taking on a known task with
branch prerequisites settled, prepare the integration worktree before interviewing. Reuse
prior findings, decisions, specs and tickets. Do not decompose again on resume.

Use the routing guide's readiness and invocation rules. Ask focused questions directly.
Run eligible specialist stages within scope. During an interview, use the guide's Terminology
action for new terms or lasting decisions. Follow project rules for glossary and ADR edits.
For manual stages give the guide's next prompt and stop. Never run it for the user.

For Implementation or One run only, read `docs/agents/build-prompts.md`. If missing,
recommend setup-ai-sdlc and stop. Offer a single agreed change in this session if already
in the verified task worktree. Use fresh context for plan tickets and One run. Include
the checkout guard and actual build prompt, even when the user must switch sessions.
Leave worker creation and merging to the one-run coordinator.

## Prepare for edits

After project gates pass, recheck agreed backlog items on branch creation or adoption
in any checkout. Claim them with one minimal plan or verify existing claims. Stop on conflicts.

1. Resolve required issue and approval gates first. For new work choose the target in order
   from explicit intent, existing plan, project rules, then remote default. Check existing PRs
   for conflicts. Fetch the intended remote branch and use its fetched commit as base.
   In a local-only repository use the verified tip of an unambiguous local target.
   Ask if unclear. Stop on fetch failure. Never inherit an unrelated current branch.
2. Unless the user explicitly chose this checkout, isolate even trivial edits and probes.
   Follow project naming and path rules. Otherwise use `<type>/<slug>` and the ignored
   `.claude/worktrees/<slug>/` across CLIs. Reuse the task slug where possible. Keep an existing
   scratch slug stable even if project naming differs. Inspect `git worktree list --porcelain`, branch
   history and ownership. Reuse a clean unclaimed pre-created checkout (even detached) only
   at the expected location and tip. Stop on unexpected commits, edits or occupancy.
   Never reset, stash or switch the original checkout automatically.
3. For new or unprepared linked worktrees only, prepare resources as follows.
   If records are needed ensure the main checkout's ignored `.scratch/` exists before linking.
   Use the project's required creation tool if specified. Otherwise create with the bundled
   helper from the original checkout, using the verified base, branch and absolute path:

   ```sh
   python3 "<absolute-installed-start-directory>/scripts/worktree.py" --base "<commit>" --branch "<branch>" --path "<absolute-worktree>"
   ```

   For broad include patterns, unusual links or unfamiliar setup, run the helper with
   `--dry-run` before applying resource changes. Review the selected paths for sensitive
   files and conflicts. A preview with `--checkout-only` skips resource discovery.

   If project setup needs an unconfigured checkout first, add `--checkout-only` for the creation step.
   Run required project setup in the target. After external creation or setup, run the helper
   normally to fill missing resources. Verify with `--check` before switching.
4. If outside the chosen checkout, switch the session natively when possible.
   In Claude Code pass the existing worktree's absolute `path` to EnterWorktree. Expect
   approval outside `.claude/worktrees/`. If declined, stop. If unavailable, offer a manual
   switch to the same tree. A shell directory change does not switch sessions.
   If the user must switch, stop and offer `/cd <absolute-worktree>` in an idle CLI that
   supports it. If switching fails or skills disappear, offer a fresh launch before reinstalling:
   `codex -C '<absolute-worktree>'` or `cd '<absolute-worktree>' && claude`. Keep permissions
   intact. Include a continuation with task, route, evidence, constraints, expected root
   and branch, checks, remaining steps and any pending binding (issue key and project procedure).
   No routine HANDOFF.md is needed.
   Only an explicit user choice permits working via absolute paths from the original session.
5. Before edits after creation, a switch or restart, verify the real session location, Git root and
   branch, write permissions, applicable instructions and required skills. Stop on mismatch.
   Use only needed dependencies. No implicit secret copies, costly jobs or shared services.
   Verify access to assigned inputs and resolve relative instruction imports from their actual
   locations in the target, including nested references outside the helper's supported paths.
   Report missing or inaccessible imports and stop before edits until resolved.
   For explicitly authorized per-command work, verify the same details in the assigned
   directory. Reuse verified setup and checks while the environment is unchanged.
6. Bind the confirmed issue only if required, in that verified worktree before implementation.
   Check for an existing binding first. Reuse a match and stop on a conflict. If verification
   or binding fails, report what remains blocked.

## Investigation and diagnosis

Explore local questions directly. For Diagnosis follow the guide's scope and stopping rules.
Constrain the specialist to diagnosis when a fix was not requested, or investigate directly
if needed to avoid unintended edits. Isolate probes and always remove them. Report evidence,
cause or uncertainty. Save findings per tracker rules when needed for a decision or later work,
including deferred fixes and useful failed hypotheses. Reading or saving alone needs no claim
or branch. Accept an explicit follow-up to fix in this session or via a later start.

For an authorized bug fix, add a regression test where feasible, verify it fails before the
fix and passes after, then rerun the original scenario. Explain any testing gap. Apply this to
Direct fixes too. If scope expands, reassess the route before proceeding.

## Direct and standalone fixes

For Direct, make only the requested low-risk change. No routine plan or implementation command.
For Direct changes and explicitly requested standalone fixes completed by Diagnosis, run required
checks, inspect the diff and commit only this change once checks pass and project gates allow.
Explain the root cause in fix commits. Respect explicit limits. Inside a ticket, return to
its workflow without a separate automatic commit.
Report the checkout, branch, commit and checks. Follow the guide for any required fresh
post-commit review. Never publish, merge or clean up.
