---
name: start
description: Start or resume one task in an isolated checkout, or recommend the next backlog item. Only on explicit user invocation.
disable-model-invocation: true
---

# Start one task

Use the user's arguments or a clear task from this conversation. If unclear, ask which task.
Respect scope limits and project gates.
In Codex also read `CLAUDE.md` and `CLAUDE.local.md` when present.
Read project instructions and `docs/agents/routing.md` from the project root.
If the guide is missing, recommend setup-ai-sdlc and stop.

## Resolve one task

Read `docs/agents/issue-tracker.md` from the active repository root for plan lookup, backlog
and maintenance rules. Use the user’s wording to determine scope. Clarify conflicts first.

A trailing `auto` after a task requests all permitted steps, including a standalone
fix. Accept equivalent user wording such as “fix it”. A bug ID alone authorizes
diagnosis and clarification only. Explicit limits take precedence. Preserve intent
across checkout switches.

**For `/start next` even with `auto`:** Ignore any task from the conversation. Use the tracker’s
priority rules to find the first eligible backlog item. Skip blocked or claimed items.
Show its ID, title, reason and the CLI-specific command to start it, or report that none
qualify. Stop here. Never claim, write files, create a branch or worktree, or begin the task.

- Resolve backlog IDs through `.scratch/backlog/BACKLOG.md`. Check dependencies, claims
  and Related items before taking work.
- For a bare slug like `export`, look for an exact task folder `.scratch/export/` before
  treating it as free text. Resume only an unambiguous match in this repository. Ask if it
  conflicts with another reference. Exclude shared directories such as `.scratch/backlog/`.
- Look up tracker IDs and URLs read-only through the project integration. If unavailable, immediately state
  what could not be verified, what can continue locally and what is blocked. Continue permitted
  local work only. Never infer absence or create duplicates. If a required issue is genuinely
  missing, suggest candidates and let the user choose or approve creation. Never independently change
  status, assign users or create external issues or subtasks without authorization.
- Follow exact links. Search by full ID in relevant tracker records, plans, specs,
  investigations and Git refs. Avoid scanning all of `.scratch/`, logs or generated data.
  A shared issue key alone cannot identify a task. Confirm
  which references belong to this task before claiming. For unrelated tasks suggest
  separate sessions and ask which to start. Read relevant evidence across repositories
  during diagnosis without asking which repository to fix first. Keep edits in the
  selected repository.

Use tracker requirements, agreed spec, plan decisions, investigation evidence and backlog
context to apply the routing guide’s readiness checks before selecting a solution.
For an obvious Direct request in free text, check the
current branch, worktrees and obvious conflicts. For larger changes or unexplained bugs,
search relevant titles, summaries and branch names without loading the entire backlog or
all plans. Ask before treating similar work as the same task. Leave read-only questions in place.
Show the task, route, reason, target and worktree
when known. Proceed without routine approval. Use the guide's native prompts and model rules.
Only Direct implements here without a specialist skill. Never invoke start yourself.

## Resume before creating anything

Apply the tracker's lookup rules. Verify claims, worktrees, local changes, commits and PR
state. Use the routing guide's project state and readiness rules to resume at the last
verified stage. Apply recovery rules before proposing dispatch. Preserve claims and
interrupted work. Resolve status-only requests before preparing a checkout.

- Reuse the existing task worktree. Stop for a lock, unfinished Git operation or another
  active session. A clean tree or an in-progress ticket alone cannot establish ownership.
  Clarify uncertain activity. Never restart workers automatically.
- For interrupted edits, show the affected files and ticket. If they belong to this task
  and the prior session has ended, ask before continuing in place unless the user
  already requested resuming those edits. Preserve the edits and include them in any handoff.
  Verify setup, root, branch, resources and permissions in place. Use read-only worktree checks.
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
Never create a backlog item for an external issue alone. Follow tracker criteria for a plan.
A worktree, issue binding, interview or handoff alone never requires a plan.

## Design and build handoff

For a planning-only request defer isolation until project edits. When starting a known
task, prepare or reuse the integration worktree once branch prerequisites are settled,
before the interview or the first manual handoff, even if Full goes straight to Specification.
Reuse findings, decisions, specs and tickets. Do not repeat decomposition on resume.

Use the routing guide for open decisions, recommendations and manual invocation.
Run eligible specialist stages within scope. During an interview, use the guide's Terminology
action for new terms or lasting decisions. Follow project rules for glossary and ADR edits.
For manual stages give the guide's next prompt and stop, even with `auto`.

For Implementation and One run use the guide's short prompts, checkout guard and context
rules. Check `docs/agents/build.md` is accessible. Leave worker preparation and merging to the coordinator.

## Prepare for edits

Before taking isolated work, verify the worktree skill and its helper are installed.
If missing, stop and recommend updating via setup-ai-sdlc.
After project gates pass, recheck agreed backlog items on branch creation or adoption
in any checkout. Claim them with one minimal plan or verify existing claims. Stop on conflicts.

1. Resolve required issue and approval gates. Use the routing guide's target precedence.
   For a new branch fetch and verify the exact target tip unless pinned or explicitly local.
   In a local-only repository verify the local target. Stop on conflict or fetch failure
   unless the user accepts a known base. Never inherit an unrelated current branch.
2. Unless the user chose this checkout, use the worktree skill to prepare and enter the
   task checkout. Pass the verified base, branch and path using
   project rules or `<type>/<slug>` and `.claude/worktrees/<slug>/`. Keep the scratch slug
   stable. If records are needed, ensure main's ignored `.scratch/` exists before linking.
   Reuse existing work and preserve interrupted edits. For a manual switch pause and resume
   here after verification. Include route, evidence, constraints and pending binding in any
   fresh-session continuation. Never repeat start, claims or creation just to switch.
3. Before edits or handoff verify physical root, expected branch, required instructions,
   imports, skills, inputs and permissions in the chosen checkout. Stop on mismatch.
   Keep the shell rooted there. Use absolute paths or subshells for shared records.
   Work by per-command directory only on explicit request. Avoid implicit secret copies,
   costly jobs and shared services.
4. Bind only in the verified checkout, immediately before the first action that requires
   it under project rules, including gated diagnostic edits. Unless explicitly required,
   skip binding for worktree entry and read-only diagnosis. Reuse a sufficient binding.
   A branch name alone may be insufficient. Announce status changes, time tracking or
   other material effects before binding. Clarify unknown or out-of-scope effects first.
   On conflict or failure stop gated work and report what remains blocked.

## Investigation and diagnosis

Begin permitted diagnosis without asking again. Reuse valid findings. For substantial
investigations use diagnosing-bugs within scope or investigate directly if the skill
would exceed it. Isolate and remove probes. Save useful evidence, uncertainties and
rejected hypotheses per tracker rules. Findings alone need no claim or branch.

Apply Readiness in this session. For “diagnosis only”, stop after reporting findings
and a recommendation. Otherwise start `grilling` when Readiness calls for Interview.
If the requested work spans repositories or needs a scope split, propose the split
and wait for user agreement before even the local fix. Reading evidence elsewhere
alone needs no approval. Without fix authorization, offer the next step and stop.

For an authorized bug fix, add a regression test where feasible, verify it fails before the
fix and passes after, then rerun the original scenario. Explain any testing gap. Apply this to
Direct fixes too. If the symptom persists or evidence contradicts the approach, follow
the routing guide before continuing. Preserve findings and existing edits. Never tune
checks to known failures. When calibrating, reserve independent validation examples if feasible.

## Direct and standalone fixes

For Direct reuse a just-verified base. Before first edits on an existing unpinned branch
refresh the target. Use `git merge --ff-only <verified-sha>` only if strictly behind, clean,
idle and free of untracked files, unique commits, locks, Git operations, workers and files at risk. Recheck
HEAD, instructions, resources and assumptions after updating. Preserve divergent work.
Make only the requested low-risk change. No routine plan or implementation command.
For Direct changes and authorized standalone fixes completed by Diagnosis, run required
checks, inspect the diff and commit only this change once checks pass and project gates allow.
Explain the root cause in fix commits. Respect explicit limits. Inside a ticket, return to
its workflow without a separate automatic commit.
Run the routing guide’s Review automatically after committing. On completion or a blocker,
use its Implementation summary and Ship readiness rules. Include checkout, branch,
commit and checks briefly. Never publish, integrate feature work or clean up.
