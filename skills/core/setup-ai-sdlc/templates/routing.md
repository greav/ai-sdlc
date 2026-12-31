# Choosing the next step

Respect the requested scope, route and project gates. Flag material risks and clarify
conflicts, ownership or cross-repository changes. Verify relevant progress against Git and the PR host as needed.
Use the first applicable step, then Readiness if none fits. Current decisions clarify stale records.

## Before recommending or starting work

Open decisions in discussion, findings or plans block only dependent work. Use Readiness
to resolve them. Continue independent work.
If the original symptom persists or new evidence undermines the approach, pause affected
work even after approval or passing tests. Preserve progress, flag affected results for
recheck and recommend the next investigation. Ask before changing agreed behaviour, scope, architecture or checks.
Address regressions caused by the current work within agreed scope. Propose separate
tasks for independent defects, other components or substantial scope growth. Never create
external issues without authorization.
After agreement update only affected artifacts. Never restart the whole plan by default.

## After a command

| Outcome | Next action |
| --- | --- |
| Setup stopped early | Follow its handoff in the active CLI. Restart only if the installed skill is undiscovered. After installation use project state below. |
| Design settled | Summarize decisions and apply Readiness here. For architecture work reuse the task branch or create `refactor/<slug>` at build time. |
| Interview outgrew context or repeatedly needed prototypes | Handoff, move the file into shared scratch, reset context and Map from it. |
| Specification written | Tickets here. |
| Tickets approved, Map advanced or a change committed | Use project state below. See context rules before switching. |
| Standalone bug fixed and reproduction verified but changes uncommitted | Commit here. Inside a ticket resume that ticket instead. |
| Review found problems | Apply [After review](#after-review). Offer Retro after fixes for recurring or systemic issues or a major missed defect. |
| Session went badly, searched too long or lacked information | Retro before clearing context. |
| Test failure still unexplained after one or two attempts | Diagnosis here. |

## Project state

On resume check the matching PR first. Report open PR draft status, checks and feedback.
Offer to address feedback. Act only on request. Stop if just waiting for review.

| Evidence | Next action |
| --- | --- |
| Missing or unusable docs/agents/issue-tracker.md | Setup. Use Upstream setup only for a manual handoff requested by the installer. Preserve external integrations. |
| Merged PR or verified project-approved direct merge | Offer Cleanup for remaining resources. If symptoms persist, clarify whether this is the same defect or a new one first. |
| PR closed without merge | Ask how to proceed before resuming. |
| No product code yet | Design around purpose, users and first version. Research first if comparing stacks. |
| Interrupted work or uncertain activity | Use Recovery below. |
| Branch checked out elsewhere | Continue there after checking ownership, then apply the following rows. |
| Map with open questions | Map. |
| Settled map without spec | Specification from map. |
| Spec awaiting decomposition, even with a ticketless plan | Tickets from spec. |
| Only manual checks remain | User checks and reports back. |
| Ready approved tickets | Next eligible ticket per tracker or One run below. Pending manual checks alone need not block others. |
| Other unfinished tickets | Identify blockers or resume confirmed unfinished work. Never restart workers blindly. |
| All tickets done or standalone work verified | Apply [Review](#review). Once satisfied, offer Ship for unpublished changes or a missing PR. Otherwise report remaining steps and leave merge to the user. |
| Idle default branch with no explicit or contextual task | Recommend start for the first eligible backlog item per tracker. |

### Recovery and dispatch

Compare plan status with Git, results and activity. Clarify uncertain ownership and
unfinished Git operations first. Resume confirmed edits in place, integrate existing
worker commits or finish remaining checks. Investigate unsupported completion claims.
Retry empty work only after the previous worker stopped and the cause is resolved.

Require approved Verification for tickets needing tests. Reuse explicit spec approvals.
Prefer One run for two or more independent ready tickets with isolation and no active workers.
Prefer single Implementation for one ticket, critical overlaps or chains. Honor explicit
requests to coordinate sequentially.

### Review

Project rules take precedence. Run **one automatic round** of `code-review` per task
after the standalone commit or final integration. A new ticket, session or build
invocation does not restart the count. Skip permitted trivial low-risk edits.
Status, advice and Ship never launch review.

Verify the checkout, clean state, HEAD and comparison base. Use the verified remote
target (including a stacked PR’s parent) over a stale local branch. Respect explicit
pins and local-only targets. Stop on ambiguity or unexpected changes.

Check plan Notes and any matching `.scratch/<slug>/investigation.md` for prior review.
Verify isolation and both results. Match task, base, tip and scope against Git.
During implementation run the initial round if none was done. After a full independent
round assess later changes under [After review](#after-review).

A moving target, rebase or squash alone warrants no repeat review. Compare the old
and current feature diffs locally without subagents (e.g. `git range-diff` for a rebase,
net diffs for a squash). Carry coverage forward for equivalent changes. Inspect conflict
resolutions and target interactions, rechecking affected behaviour when executing.
If coverage cannot be established, use the incomplete-review fallback below.

Before launching either reviewer, check isolation settings for **both** calls.
Use fresh non-fork agents in Claude Code and explicit `fork_turns="none"` on each
Codex call. If isolation is unavailable, skip dispatch and use the fallback below.
Launch Standards and Spec in parallel, read-only. Pass only checkout, base and HEAD
SHAs, commits, agreed scope, decisions and evidence pointers. Use the original request
when no spec exists. Omit implementation history, reasoning and expected conclusions.
If reviewers cannot read Git, pass the complete verified diff inline when safe and feasible.

Wait for both reports. Verify coverage and unchanged refs, then report the range
and findings. If isolation, inputs or coverage are missing, flag incomplete review.
For uncovered work give a fresh-session Review prompt with the verified base and
scope. Status reports the gap only.

#### After review

During implementation, fix confirmed defects, mandatory standards violations and
material test gaps within scope. Assess likelihood and impact of hypothetical risks.
Leave cosmetic preferences alone. Keep review-only requests read-only. Ask before changing
requirements, architecture or scope.

Inspect the follow-up diff, verify fixes with relevant tests and required project
checks, then commit within authorization. Assess remaining risk using existing
unit, regression, integration, property-based test and eval results. If the approach
fails or new material problems emerge, stop and recommend next steps.

A reviewed implementation with verified corrections and no unresolved material
findings satisfies Review. Do not automatically repeat it after fixes. For substantial
behaviour or architecture changes, security or data integrity risks, systemic issues
or significant gaps in verification, explain the risk and recommend a focused review.
Use the last independently reviewed ancestor or its verified equivalent through HEAD.
If no such boundary exists, use the verified target and identify the new work.
Let the user decide unless project policy requires review. Recommendations alone
never block Ship. Missing required review or unresolved material findings do.
For a new request use Revision in a fresh session and assess its scope separately.

## Implementation summary

When implementation ends or pauses on a blocker, the coordinator or single implementer
reports once for the whole task, including review fixes. Fold automatic review findings
into this summary, keeping Standards and Spec distinct. Skip per-ticket reports during
a coordinated build. Update progress and decisions in any existing plan first.

Keep compact evidence in plan Notes. Record checks by commit and deferred review.
For completed rounds preserve the base and reviewed HEAD, isolation, Standards and
Spec results, material findings, verified fix commits and remaining risks. Without a
plan, append this review evidence to the task’s ignored `.scratch/<slug>/investigation.md`
before handoff or completion, creating it only for a substantive review. Identify the
repository and branch. Never create a plan just to report.

- Start with what changed for the user and [Ship readiness](#ship-readiness). Use existing
  evidence. Never invoke status, rerun checks or repeat review just for this summary.
- Separate fixes, new regressions, baseline issues and verification gaps. State the impact.
  For visual work show 1–3 existing before/after examples including regressions when present.
  Explain what to look for, compare approved references when relevant and link the full report.
- For each decision ask a specific question, explain whether it blocks publication and
  recommend an option with a reason. End with one next step and a ready command if needed.
- Omit empty sections. Use a sentence or two for trivial edits, 5–10 lines for ordinary
  fixes and a structured summary for complex work.

### Ship readiness

Match each required acceptance criterion across the whole task to applicable evidence
or an explicit, permitted waiver. A done label or passing suite alone cannot establish
coverage. Report gaps and their impact, including any decision needed.

- **No** for any known blocker, even with evidence gaps. Examples include an unmet
  criterion, a required check known to be skipped (including a restricted holdout),
  unfinished tickets, pending required review, a missing push remote or prohibited publication.
- **Unknown** if no blocker is known but evidence is missing or stale. Say what would
  resolve it. Missing proof alone does not establish a skipped check.
- **Yes** only when all applicable ship prerequisites are met.

For an existing PR report its last verified state, checks, pending feedback and
unpublished changes instead. Distinguish publication from merge readiness.

## Readiness

Check relevant code, tests and history. Revisit only doubtful findings. Separate symptoms,
hypotheses and confirmed causes. Clarify the goal first if it determines what to test.
Before settling on a solution, check assumptions that could change it using the smallest
useful test, preferably a reported example. State evidence gaps. For substantial unknowns
propose a bounded investigation or research ticket and keep dependent choices provisional.

If reported examples contradict the defect description, reassess the case for a fix.
Explain what is confirmed and whether to proceed, investigate further or stop.
A synthetic example can justify a fix without production reproduction when it
demonstrates a clear correctness, safety or contract violation.

| Need | Action |
| --- | --- |
| Local facts or feasibility | Explore using code, data or a bounded technical experiment. |
| Unexplained defect or regression | Diagnosis. Confirm simple causes directly. Check the symptoms regardless of issue type. |
| Substantial external primary-source investigation | Research. Check isolated facts directly. |
| Throwaway UI or interactive logic demonstration | Prototype with explicit consent. |
| Working code is hard to change | Architecture. |
| Domain terms need agreement | Terminology. |
| One or two simple questions only the user can answer | Ask directly. |
| Interdependent product or design choices | Interview. Use Terminology for lasting decisions. Offer manual Design for an explicit interview with docs. |

After diagnosis, summarize the cause and evidence. If unconfirmed, report uncertainty
and stop before a fix. Otherwise reassess here within scope. Resolve routine choices locally.
When asking, explain trade-offs and recommend an option when evidence supports it.
Skip interviews when decisions are settled.

For an authorized standalone fix (including `/start <task> auto`), continue Diagnosis
through TDD and repair when the remedy is unambiguous, verification boundaries are
settled and no decomposition is needed. Otherwise resolve decisions or offer Full.
For manual fixes reuse the fix branch or create `fix/<slug>` from the verified
target before edits. Inside a ticket stay on its branch.

Choose by outcome regardless of issue, file, test or acceptance criterion count.
Check the original outcome when possible. Disclose gaps and never claim an unresolved fix.

| Ready work | Action |
| --- | --- |
| Clear, local, low-risk, easily verified edit | Direct. Skip planning. If unsure use Implementation. |
| One coherent outcome feasible in one pass | Short → Implementation. |
| Outcomes worth splitting, substantial dependencies or too much for one pass | Full → sketch the split and offer Specification or Tickets. Reuse existing artifacts. |

## Prompts

Render commands as `/implement` in Claude Code or `$implement` in Codex CLI.
Substitute the skill, actual paths and arguments.
Check the selected skill's installed `SKILL.md` through links, CLI discovery and policy.
A glob miss is inconclusive. After switching try a fresh launch before repair.
If missing, recommend setup-ai-sdlc, offer permitted alternatives and wait for a choice.
Respect installed restrictions. Offer manual commands and stop. Only the user invokes start, Setup, Design,
Specification, Tickets, Implementation, One run, Ship and Cleanup. Never auto-publish or change PR state.

| Action | Prompt |
| --- | --- |
| Setup | `/setup-ai-sdlc` |
| Upstream setup | `/setup-matt-pocock-skills` |
| Terminology | `/domain-modeling <unsettled terms>` |
| Interview | `/grilling <task and open decisions>` |
| Design | `/grill-with-docs <desired outcome or @backlog-file>` |
| Explore | `Investigate <question>. Report evidence and remaining uncertainty.` |
| Diagnosis | `/diagnosing-bugs <steps, expected and actual results, scope and stopping point>` |
| Architecture | `/improve-codebase-architecture <area>` |
| Research | `/research <question>` |
| Prototype | `/prototype <question>` |
| Direct | `Make <change> and run the applicable checks.` |
| Handoff | `/handoff The next session will chart a wayfinder map.` |
| Map | `/wayfinder @<handoff or map path>` |
| Specification | `/to-spec <agreed design or @map-file>` |
| Tickets | `/to-tickets @<spec> Follow docs/agents/issue-tracker.md. Propose models and test boundaries with the split. After approval, write local tickets only and update <plan path>. Preserve existing progress and decisions. For the next build use the full prompt from docs/agents/routing.md.` |
| Commit | `Run required checks. If they pass, commit only this fix and explain the root cause in the message.` |
| Review | `/code-review <verified-base> <if applicable: spec @spec, decisions in @plan Notes>` |
| Resolve | `Fix findings that need no decision from me. List the rest.` |
| Revision | `Make <change> and update @<plan>.` Without a plan: `Make <change> on the current feature branch.` |
| Retro | `/retro` |
| Ship | `/ship` |
| Cleanup | `/cleanup` |

## Context and models

Stay in one session through investigation, interview, spec, tickets and optional what-next.
Keep context for Short, fixes and ongoing coordination. Prefer fresh context for a new plan
ticket or One run. Before suggesting `/clear`, verify that decisions,
evidence, approved checks, dependencies, progress and required guides survive the reset.
Address gaps first. Never reset mid-task, just to switch checkout or in fresh context.

Keep the current model for manual implementation, including tickets. Assignments guide
workers only. Honor user choices. Prefer Opus for coordination and review when available.
Suggest a native model switch separately only when useful and supported.

## Build prompts

Keep manual work here if suitable. For isolation offer worktree create or start for task
routing. Respect ownership. Enter the verified task checkout before building.

Resolve target from explicit intent, matching PR base, plan Target or legacy Notes,
project rules, then remote default. Clarify conflicts. For Build check [build.md](./build.md)
is accessible in the intended checkout. If missing stop and suggest setup. The executor
reads it in full. Fill one prompt with actual values.

**Implementation**

```text
/implement <agreed change or @ticket-path>
Read and follow @docs/agents/build.md in full before work. Stop if unavailable.
Project rules override conflicting skill defaults.
Reuse <branch>. Target <target>. Do not reset or publish.
```

**One run**

```text
/implement-spec @.scratch/<slug>/spec.md
Read and follow @docs/agents/build.md in full before work. Stop if unavailable.
Project rules override conflicting skill defaults.
Reuse <branch> for integration. Target <target>. Do not reset, push or open a PR.
```

For a prepared worktree insert immediately after the command:
`First verify the initial session root <absolute-path> and branch <branch> before switching,
editing or delegating. Stop on mismatch.`
For manual work in a free checkout, adapt the reuse line to switch to a free existing
branch or create one from the verified target. Include plan path for tickets and One run.
Add agreed backlog IDs, pending binding, recovery evidence and special constraints as needed.
